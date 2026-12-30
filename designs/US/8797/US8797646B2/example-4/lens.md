# Spotting telescope for a camera with relay zoom, 500 to 1500 mm, example 4

- lens: US8797646B2/example-4
- source: US8797646B2
- example: Fourth Example, Tables 1 and 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 500 to 1500
- f_number: 5.88 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A telescope by Nikon Vision with an erecting prism and a zoom part that brings the first picture
onto the sensor of a camera, from the patent "Relay zoom system". The front lens, 85 mm wide, is the
same in all five examples.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d18 | d23 | d30 |
|---|---|---|---|---|---|
| 1 | -500 | 5.88 | 31.674 | 69.65 | 60.083 |
| 2 | -1000 | 11.76 | 13.208 | 42.605 | 105.593 |
| 3 | -1500 | 17.65 | 18.984 | 18.372 | 124.049 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.5 | 1.73350 / 51.1 |  |
| 2 | 154.115 | 12 | 1.49782 / 82.5 |  |
| 3 | -333 | 0.5 | air |  |
| 4 | 150.348 | 9.5 | 1.49782 / 82.5 |  |
| 5 | infinity | 195.137 | air |  |
| 6 | -135.38 | 4 | 1.72825 / 28.3 |  |
| 7 | -43.874 | 2 | 1.62374 / 47.1 |  |
| 8 | 90.1 | 27.977 | air |  |
| 9 | 99.35 | 4.5 | 1.51823 / 58.9 |  |
| 10 | -82.48 | 2 | 1.64769 / 33.9 |  |
| 11 | -310.75 | 24.621 | air |  |
| 12 | infinity | 57.37 | 1.51680 / 64.1 | erecting prism |
| 13 | infinity | 2 | air |  |
| 14 | infinity | 107.72 | 1.51680 / 64.1 | erecting prism |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 3 | 1.51680 / 64.1 | erecting prism |
| 17 | infinity | 31.4 | air |  |
| 18 | infinity | d18 | air | first picture |
| 19 | -400 | 2.5 | 1.71736 / 29.5 |  |
| 20 | 71 | 8 | 1.62041 / 60.1 |  |
| 21 | -71 | 0.5 | air |  |
| 22 | 86.166 | 5 | 1.71300 / 53.9 |  |
| 23 | -400 | d23 | air |  |
| 24 | 20.12 | 3.2 | 1.71300 / 53.9 |  |
| 25 | -42.73 | 3.2 | air |  |
| 26 | -16.78 | 1.6 | 1.64769 / 33.9 |  |
| 27 | 17.2 | 5.4 | air |  |
| 28 | -36 | 1.5 | 1.61772 / 49.8 |  |
| 29 | 40 | 4 | 1.71300 / 53.9 |  |
| 30 | -15.716 | d30 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -500 | mm | 0.35 | printed | Table 5 |
| f_2 | focal length | position 2 | -1000 | mm | 0.35 | printed | Table 5 |
| f_3 | focal length | position 3 | -1500 | mm | 0.35 | printed | Table 5 |
| f1 | focal length of the first group of the zoom part (surfaces 19 to 23) |  | 63 | mm | 0.05 | printed | Table 5 |
| f2 | focal length of the second group of the zoom part (surfaces 24 to the end) |  | 50 | mm | 0.05 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the focal lengths without a sign. They are negative here, for the light forms a
  picture inside the system.
- All three printed focal lengths follow within 0.1 mm, and the picture lies within 0.03 mm of the
  printed place.
- The front lens and the prism stand in Table 1; the zoom part goes on with the surface numbers
  behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
