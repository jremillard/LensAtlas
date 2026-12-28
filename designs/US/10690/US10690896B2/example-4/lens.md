# Zoom lens, 14 elements, 18.5 to 53.4 mm, f/3.62 to 5.88

- lens: US10690896B2/example-4
- source: US10690896B2
- example: Example 4, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.62 to 5.88
- half_field_deg: 40.3 to 15.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
device, and production method for variable magnification optical system". It has 14 elements and 2
aspheric surfaces. The focal length is 18.5 to 53.4 mm at f/3.62 to 5.88, with a half field of 40.3
to 15.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.62 | 40.295 | 37.04 | 6.41 | 3.03 | 1.7 | 8.27 | 41.809655 |
| 2 | 35 | 4.6 | 22.945 | 12.65 | 7.23 | 1.94 | 5.44 | 4.81 | 57.962297 |
| 3 | 53.4 | 5.88 | 15.38 | 3.4 | 7.4 | 1.78 | 9.04 | 1.2 | 74.714523 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.27 | 1.2 | 1.58913 / 61.22 | element 1 |
| 2 | 80 | 0.5 | air |  |
| 3 | 95.02 | 1.5 | 1.58913 / 61.22 | element 2 |
| 4 | 20.08 | 0.17 | 1.56093 / 36.64 | element 3 |
| 5 | 17.11 | 8.89 | air | asphere |
| 6 | 88.5 | 1.4 | 1.62299 / 58.12 | element 4 |
| 7 | 20.9 | 4.97 | 1.84666 / 23.8 | element 5 |
| 8 | 39.72 | d8 | air |  |
| 9 | 91.28 | 1.69 | 1.48749 / 70.31 | element 6 |
| 10 | -64.46 | d10 | air |  |
| 11 | -31.66 | 0.8 | 1.7725 / 49.62 | element 7 |
| 12 | -113.87 | d12 | air |  |
| 13 | 45.03 | 2.87 | 1.60311 / 60.69 | element 8 |
| 14 | -44.31 | 0.1 | air |  |
| 15 | 28.29 | 4.12 | 1.48749 / 70.31 | element 9 |
| 16 | -25.69 | 0.8 | 1.84666 / 23.8 | element 10 |
| 17 | -63.83 | 0.75 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -76.88 | 2.44 | 1.80518 / 25.45 | element 11 |
| 20 | -14.69 | 0.8 | 1.7495 / 35.25 | element 12 |
| 21 | 39.81 | d21 | air |  |
| 22 | 87.75 | 1.3 | 1.52444 / 56.21 | element 13 |
| 23 | 100 | 1.63 | air | asphere |
| 24 | -130.16 | 2.1 | 1.48749 / 70.31 | element 14 |
| 25 | -24.08 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 7.02973E-06 | 1.5375E-08 | -2.66094E-11 | 4.94903E-14 |
| 23 | -1 | 2.52535E-05 | 1.69828E-07 | -4.24774E-09 | 3.75173E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.82 | mm | 0.175 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.295 deg, position 1 | 14.25 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.84 | mm | 0.239 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.07 | mm | 0.304 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: thicknesses, aspheric
  terms.
- The printed back focus row (43.82, 59.84, 76.07) repeats that of the preceding example and
  contradicts the printed total lengths.
- **Doubtful values** `bf_1` (calculated 41.8115), `bf_2` (calculated 58.0043), `bf_3` (calculated
  74.7145): table 5's Bf row (43.82 59.84 76.07) repeats Table 4's; TL minus the thicknesses gives
  about 41.8, 58.0 and 74.7, as calculated.
- **Doubtful value** `ih_1` (calculated 14.7501): printed Y = 14.25 is the nominal image height; the
  real chief ray at 40.3 deg lands at 14.75 (distortion).
