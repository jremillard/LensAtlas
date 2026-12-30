# Zoom lens, 10 elements, 29 to 48.4 mm, f/3.6 to 4.6

- lens: US4810072A/example-7
- source: US4810072A
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.8
- f_number: 3.6 to 4.6
- half_field_deg: 36.7 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 29 to 67.8 mm at f/3.6 to 4.6, with a half field of 36.7 to
17.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 36.7 | 30.439 | 0.434 | 2.15 | 36.678771 |
| 2 | 48.4 | not given | not given | 9.615 | 6.379 | 11.075 | 36.693029 |
| 3 | 67.8 | 4.6 | 17.7 | 0.707 | 12.324 | 20 | 36.711779 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.94 | 1.85 | 1.834 / 37.2 | element 1, asphere |
| 2 | 19.04 | 7 | air |  |
| 3 | -182.25 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 59.52 | 2.2 | air |  |
| 5 | 35.15 | 3.6 | 1.80518 / 25.4 | element 3 |
| 6 | 203.79 | d6 | air |  |
| 7 | 37.52 | 3 | 1.6516 / 58.6 | element 4 |
| 8 | -2850.43 | 1.7 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 27.27 | 3.4 | 1.60311 / 60.7 | element 5 |
| 11 | 70.79 | 0.27 | air |  |
| 12 | 19.47 | 4.3 | 1.51633 / 64.1 | element 6 |
| 13 | 42.72 | 1.15 | air |  |
| 14 | 2371.94 | 2.94 | 1.84666 / 23.9 | element 7 |
| 15 | 16.28 | 1.95 | air |  |
| 16 | 81.24 | 2.8 | 1.68893 / 31.1 | element 8 |
| 17 | -37.37 | d17 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -62.54 | 1.3 | 1.744 / 44.7 | element 9 |
| 20 | 103.44 | 3.5 | 1.589 / 48.6 | element 10 |
| 21 | -46.25 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.78E-07 | 5.86E-10 | 3.1E-12 | -6.28E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 48.4 | mm | 0.194 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 67.8 | mm | 0.271 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aspheric surface: the table marks no surface for this example. Ray tracing gives the sharpest
  picture with the terms on surface 1.
- The space D17 at the middle position is printed as 9.379. With 6.379 the focal length is the
  printed one and the image stays in its place, so one digit is wrong.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
