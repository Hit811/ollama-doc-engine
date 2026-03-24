import ReactMarkdown from "react-markdown";

export default function Viewer({ content }) {
  return <ReactMarkdown>{content}</ReactMarkdown>;
}
