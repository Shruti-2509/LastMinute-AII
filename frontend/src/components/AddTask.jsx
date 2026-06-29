import { useState } from "react";

export default function AddTask({ onAdd }) {

    const [name,setName]=useState("");
    const [deadline,setDeadline]=useState("");
    const [hours,setHours]=useState("");

    const submit=()=>{

        if(!name || !deadline) return;

        onAdd({
            name,
            deadline,
            hours
        });

        setName("");
        setDeadline("");
        setHours("");
    }

    return(

<div className="addBox">

<h2>Add New Task</h2>

<input
placeholder="Task Name"
value={name}
onChange={(e)=>setName(e.target.value)}
/>

<input
type="date"
value={deadline}
onChange={(e)=>setDeadline(e.target.value)}
/>

<input
placeholder="Estimated Hours"
value={hours}
onChange={(e)=>setHours(e.target.value)}
/>

<button onClick={submit}>
Add Task
</button>

</div>

    )

}