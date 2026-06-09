export default function AgentCard({
 title,
 content
}) {
 return (
   <div className="
      bg-gradient-to-br
      from-gray-900
      to-gray-800
      p-6
      rounded-2xl
      shadow-lg
      border
      border-gray-700
      hover:scale-105
      transition
   ">
      <h2 className="text-2xl font-bold mb-3">
        {title}
      </h2>

      <div className="text-gray-300 whitespace-pre-wrap">
         {content}
      </div>
   </div>
 );
}