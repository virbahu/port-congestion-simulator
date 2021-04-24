import numpy as np
class PortSim:
    def __init__(s,n_berths=4,crane_rate=30):
        s.n_berths=n_berths; s.crane_rate=crane_rate
    def simulate(s,n_vessels=100,seed=42):
        rng=np.random.default_rng(seed)
        arrivals=np.cumsum(rng.exponential(8,n_vessels))
        containers=rng.poisson(2000,n_vessels)+500
        berth_avail=np.zeros(s.n_berths)
        wait_times=[]; service_times=[]
        for i in range(n_vessels):
            b=np.argmin(berth_avail)
            wait=max(0,berth_avail[b]-arrivals[i])
            service=containers[i]/s.crane_rate
            berth_avail[b]=arrivals[i]+wait+service
            wait_times.append(wait); service_times.append(service)
        wt=np.array(wait_times)
        return {"avg_wait_hrs":round(np.mean(wt),1),"max_wait_hrs":round(np.max(wt),1),
                "pct_no_wait":round(np.mean(wt<0.5)*100,1),
                "berth_utilization":round(np.mean(berth_avail)/(arrivals[-1]+service_times[-1])*100/s.n_berths*s.n_berths,1),
                "avg_turnaround_hrs":round(np.mean(np.array(wait_times)+np.array(service_times)),1)}
if __name__=="__main__": print(PortSim().simulate())
