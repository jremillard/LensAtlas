# Wide-angle lens, 8 elements, 100 mm, f/4

- lens: US4062622A/example-1
- source: US4062622A
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Small size retrofocus wide
angle photographic lens". It has 8 elements with spherical surfaces only. The focal length is 100 mm
at f/4, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4.541 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.326 | 17.969 | 1.62041 / 60.3 | element 1 |
| 2 | 547.293 | 0.486 | air |  |
| 3 | 95.726 | 5.828 | 1.62041 / 60.3 | element 2 |
| 4 | 36.788 | 19.766 | air |  |
| 5 | 95.916 | 5.828 | 1.6223 / 53.2 | element 3 |
| 6 | 36.788 | 9.956 | air |  |
| 7 | 122.554 | 49.973 | 1.71736 / 29.5 | element 4 |
| 8 | -173.051 | 9.082 | air |  |
| 9 | -150.478 | 9.519 | 1.74077 / 27.8 | element 5 |
| 10 | -69.448 | 0.534 | air |  |
| 11 | -148.526 | 5.828 | 1.80518 / 25.4 | element 6 |
| 12 | 75.776 | 15.104 | 1.51823 / 59 | element 7 |
| 13 | -53.621 | 1.845 | air |  |
| 14 | -183.221 | 7.868 | 1.79952 / 42.2 | element 8 |
| 15 | -136.851 | 180.031397 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 180.03 | mm | 0.72 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- r14 is printed as +53.621 in the example and as -53.621 in claim 4. Only the minus gives the
  printed focal length and back focus.
- The patent counts the cemented face between the sixth and seventh element twice (r12, r13).
- The diaphragm lies between the fourth and the fifth group (text). The place within this space is
  not printed, the middle is used.
