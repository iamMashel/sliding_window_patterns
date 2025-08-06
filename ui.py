import gradio as gr
from sliding_window import max_sum_subarray, min_subarray_len, longest_unique_substring

def ui_max_sum_subarray(arr_str, k):
    arr = list(map(int, arr_str.split(',')))
    return max_sum_subarray(arr, int(k))

def ui_min_subarray_len(target, arr_str):
    arr = list(map(int, arr_str.split(',')))
    return min_subarray_len(int(target), arr)

def ui_longest_unique_substring(s):
    return longest_unique_substring(s)

with gr.Blocks(title="Sliding Window Playground") as demo:
    gr.Markdown("# 🔍 Sliding Window Algorithm Visualizer")

    with gr.Tab("Max Sum Subarray of Size K"):
        arr_input = gr.Textbox(label="Array (comma-separated)", value="2,1,5,1,3,2")
        k_input = gr.Number(label="K", value=3)
        output1 = gr.Number(label="Max Sum")
        btn1 = gr.Button("Compute")
        btn1.click(fn=ui_max_sum_subarray, inputs=[arr_input, k_input], outputs=output1)

    with gr.Tab("Minimum Subarray Length ≥ Target"):
        arr_input2 = gr.Textbox(label="Array (comma-separated)", value="2,3,1,2,4,3")
        target_input = gr.Number(label="Target Sum", value=7)
        output2 = gr.Number(label="Min Length")
        btn2 = gr.Button("Compute")
        btn2.click(fn=ui_min_subarray_len, inputs=[target_input, arr_input2], outputs=output2)

    with gr.Tab("Longest Substring Without Repeating Characters"):
        string_input = gr.Textbox(label="Input String", value="abcabcbb")
        output3 = gr.Number(label="Length of Longest Unique Substring")
        btn3 = gr.Button("Compute")
        btn3.click(fn=ui_longest_unique_substring, inputs=string_input, outputs=output3)

demo.launch(share=True)

