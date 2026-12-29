# Zoom lens, 11 elements, 39.1 to 145.5 mm, f/4.5 to 11.5

- lens: US6661584B2/example-3
- source: US6661584B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 145.5
- f_number: 4.5 to 11.5
- half_field_deg: 29 to 8.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 39.1 to 145.5 mm at f/4.5 to 11.5,
with a half field of 29 to 8.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.5 | 29 | 2.1 | 5.26 | 12.18 | 7.799133 |
| 2 | 68 | not given | not given | 5.47 | 4.45 | 6.37 | 28.601906 |
| 3 | 145.5 | 11.5 | 8.45 | 9.82 | 4.65 | 1.43 | 79.697806 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.666 | 0.9 | 1.72825 / 28.5 | element 1 |
| 2 | -40.682 | 0.15 | air |  |
| 3 | 27.758 | 2.4 | 1.48749 / 70.2 | element 2 |
| 4 | -35.531 | d4 | air |  |
| 5 | -48.398 | 0.8 | 1.6779 / 55.3 | element 3 |
| 6 | 32.421 | 0.88 | air |  |
| 7 | 66.104 | 1.9 | 1.805181 / 25.4 | element 4 |
| 8 | -41.927 | 0.7 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -11.581 | 0.8 | 1.612929 / 37 | element 5 |
| 11 | -26.656 | 0.46 | air |  |
| 12 | -47.383 | 3.98 | 1.48749 / 70.2 | element 6 |
| 13 | -18.841 | 0.17 | air |  |
| 14 | 38.372 | 0.9 | 1.846659 / 23.8 | element 7 |
| 15 | 17.441 | 4.89 | 1.583126 / 59.4 | element 8 |
| 16 | -19.145 | d16 | air | asphere |
| 17 | -43.969 | 2.9 | 1.84666 / 23.8 | element 9 |
| 18 | -17.596 | 0.5 | air |  |
| 19 | -17.616 | 1.3 | 1.772499 / 49.6 | element 10 |
| 20 | 147.214 | 4.17 | air |  |
| 21 | -20.882 | 1.5 | 1.772499 / 49.6 | element 11 |
| 22 | -82.552 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 1.36544E-05 | 1.98925E-07 | -1.70383E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 145.5 | mm | 0.582 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
