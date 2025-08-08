import React from "react";
import ReactDOM from "react-dom/client";
import StarRating from "./StarRating";

function Test() {
  const [movieRating, setMovieRating] = React.useState(0);

  return (
    <div>
      <StarRating color="blue" maxRating={10} onSetRating={setMovieRating} />
      <p>This movie is rated {movieRating} stars</p>
    </div>
  );
}

const root = ReactDOM.createRoot(document.getElementById("root"));
root.render(
  <React.StrictMode>
    {/* ❌ This one will trigger a warning because maxRating is missing */}
    <StarRating />

    {/* ✅ These are valid uses */}
    <StarRating
      size={29}
      color="red"
      messages={["terrible", "bad", "mehh", "good", "amazing"]}
      defaultRating={3}
      maxRating={5}
    />
    <Test />
  </React.StrictMode>
);
