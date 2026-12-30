# Zoom lens, 14 elements, 22.5 to 160 mm, f/4.6 to 7.2

- lens: US5872659A/embodiment-3
- source: US5872659A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 160
- f_number: 4.6 to 7.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 14 elements and 5
aspheric surfaces. The focal length is 22.5 to 160 mm at f/4.6 to 7.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.6 | not given | 1.535 | 17.712 | 3.854 | 6.194 | 20.99488 |
| 2 | 65 | 6.2 | not given | 19.169 | 7.15 | 0.544 | 5.269 | 44.171081 |
| 3 | 160 | 7.2 | not given | 32.331 | 0.7 | 0.491 | 4.095 | 67.952475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.93 | 4.233 | 1.8335 / 21 | element 1 |
| 2 | 59.272 | 8.416 | 1.4931 / 83.58 | element 2 |
| 3 | -508.226 | 0.1 | air |  |
| 4 | 42.314 | 4.849 | 1.4931 / 83.58 | element 3 |
| 5 | 127.549 | d5 | air |  |
| 6 | 56.729 | 0.8 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 13.802 | 5.572 | air |  |
| 8 | -32.726 | 2.391 | 1.7725 / 49.77 | element 5 |
| 9 | 198.807 | 0.896 | air |  |
| 10 | 29.251 | 2.533 | 1.8335 / 21 | element 6 |
| 11 | -160.659 | 1.231 | air |  |
| 12 | -22.548 | 2.188 | 1.7545 / 51.57 | element 7 |
| 13 | -819.679 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 12.796 | 5.311 | 1.48749 / 70.44 | element 8 |
| 16 | -36.857 | 0.1 | air |  |
| 17 | 15.851 | 3.245 | 1.48749 / 70.44 | element 9 |
| 18 | 42.707 | 1.394 | air |  |
| 19 | -22.205 | 4.303 | 1.834 / 37.05 | element 10, asphere |
| 20 | 45.319 | d20 | air | asphere |
| 21 | 27.251 | 3.36 | 1.48749 / 70.44 | element 11 |
| 22 | -16.437 | 3.306 | 1.8335 / 21 | element 12 |
| 23 | -24.971 | d23 | air |  |
| 24 | -34.642 | 1.766 | 1.84666 / 23.82 | element 13, asphere |
| 25 | -20.952 | 1.309 | air | asphere |
| 26 | -14.232 | 0.8 | 1.7545 / 51.57 | element 14 |
| 27 | -29.523 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 6.6882E-06 | 4.5599E-08 | -9.4297E-10 | 6.3093E-12 | -1.3374E-14 |
| 19 | 0 | -3.1396E-05 | 1.8607E-07 | -4.5737E-10 | -2.1406E-11 | 4.9037E-13 |
| 20 | 0 | 5.5693E-05 | 4.086E-07 | 8.7946E-10 | 3.3535E-11 | 1.1952E-12 |
| 24 | 0 | -4.8909E-05 | -5.3447E-07 | -4.7514E-09 | 2.6843E-11 | -2.2734E-13 |
| 25 | 0 | -3.419E-05 | -5.4409E-07 | -3.466E-10 | -4.1001E-11 | 1.1274E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 160 | mm | 0.64 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the third lens unit begins with the aperture. That is the plane surface 14 of
  the table.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
