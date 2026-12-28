# Zoom lens, 17 elements, 4.32 to 170.55 mm, f/1.65 to 5.6

- lens: US9250426B2/example-3
- source: US9250426B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.32 to 170.55
- f_number: 1.65 to 5.6
- half_field_deg: 34.79 to 1.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 17 elements and 5 aspheric surfaces. The focal length is 4.32 to 170.55
mm at f/1.65 to 5.6, with a half field of 34.79 to 1.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.32 | 1.65 | 34.79 | 0.5 | 29.6 | 6.86 | 4.83 |
| 2 | 64.11 | 5.13 | 2.68 | 25.93 | 4.17 | 1.91 | 9.79 |
| 3 | 170.55 | 5.6 | 1.01 | 29.4 | 0.7 | 11.2 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.318 | 1.3 | 2.00069 / 25.5 | element 1 |
| 2 | 36.09 | 5.65 | 1.43875 / 94.9 | element 2 |
| 3 | 615.719 | 0.1 | air |  |
| 4 | 40.208 | 3.31 | 1.57424 / 71.3 | element 3 |
| 5 | 130.202 | 0.1 | air |  |
| 6 | 30.004 | 3.39 | 1.59522 / 67.7 | element 4 |
| 7 | 84.292 | d7 | air |  |
| 8 | 64.552 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 6.402 | 3.08 | air |  |
| 10 | -29.516 | 1.54 | 1.95906 / 17.5 | element 6 |
| 11 | -11.005 | 0.4 | 2.001 / 29.1 | element 7 |
| 12 | 30.958 | 0.1 | air |  |
| 13 | 14.236 | 2.35 | 1.95906 / 17.5 | element 8 |
| 14 | -27.994 | 0.4 | 1.99851 / 29.5 | element 9 |
| 15 | 42.469 | d15 | air |  |
| 16 | 14.891 | 2.85 | 1.76802 / 49.2 | element 10, asphere |
| 17 | -87732.959 | 1 | air |  |
| 18 | infinity | 1.5 | air | stop |
| 19 | 24.274 | 1.15 | 1.55332 / 71.7 | element 11, asphere |
| 20 | 86.77 | 0.6 | 2.00108 / 25.5 | element 12 |
| 21 | 22.15 | d21 | air |  |
| 22 | 20.578 | 2.18 | 1.497 / 81.5 | element 13 |
| 23 | -30.515 | 0.5 | 1.9738 / 20.2 | element 14 |
| 24 | 250.872 | 0.1 | air |  |
| 25 | 22.341 | 2.21 | 1.76802 / 49.2 | element 15, asphere |
| 26 | -21.274 | d26 | air | asphere |
| 27 | -17.195 | 0.5 | 2.001 / 29.1 | element 16 |
| 28 | 11.648 | 1.45 | air |  |
| 29 | 21.034 | 1.5 | 1.82115 / 24.1 | element 17 |
| 30 | -15.279 | 0.5 | air | asphere |
| 31 | infinity | 2.2 | 1.516 / 64.2 |  |
| 32 | infinity | 3.89 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -1.41886 | 4.53385E-05 | -3.73336E-07 | 9.91428E-11 | 2.73869E-11 |
| 19 | -5.19472 | -5.69575E-05 | 1.13763E-06 | 1.15575E-08 | -3.74154E-10 |
| 25 | -4.6487 | 8.09062E-05 | -1.01317E-05 | -1.19226E-07 | 0 |
| 26 | 0 | 1.7091E-04 | -1.49125E-05 | 5.11242E-08 | 0 |
| 30 | -22.0777 | -9.66161E-04 | 4.40442E-05 | -2.03621E-06 | 6.0177E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.32 | mm | 0.0173 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 34.79 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 64.11 | mm | 0.256 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.84 | mm | 0.0321 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 2.68 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 170.55 | mm | 0.682 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.84 | mm | 0.0853 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.01 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.82179), `ih_3` (calculated 3.07117): the printed height
  is that without distortion.
