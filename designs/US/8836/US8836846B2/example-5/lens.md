# Zoom lens, 11 elements, 16.48 to 48.5 mm, f/3.61 to 5.78

- lens: US8836846B2/example-5
- source: US8836846B2
- example: Numerical Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 3.61 to 5.78
- half_field_deg: 42.42 to 16.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 11
elements and 6 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/3.61 to 5.78, with a
half field of 42.42 to 16.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.61 | 42.42 | 23.943 | 3.195 | 3.09 | 13.269925 |
| 2 | 28.2 | 4.78 | 27.02 | 10.217 | 4.486 | 4.95 | 19.313723 |
| 3 | 48.5 | 5.78 | 16.33 | 0.8 | 8.975 | 6.35 | 26.008725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.693 | 1 | 1.881 / 40.14 | element 1 |
| 2 | 13.288 | 0.1 | 1.5342 / 41.73 | element 2 |
| 3 | 12 | 4.547 | air | asphere |
| 4 | 18.821 | 2.069 | 2.00272 / 19.32 | element 3 |
| 5 | 28 | d5 | air |  |
| 6 | 13.539 | 2.216 | 1.6935 / 53.2 | element 4, asphere |
| 7 | 169.553 | 1.8 | air | asphere |
| 8 | infinity | 0.5 | air | stop |
| 9 | 10.117 | 3.293 | 1.497 / 81.61 | element 5 |
| 10 | -37.873 | 0.7 | 1.834 / 37.34 | element 6 |
| 11 | 8.635 | 1.172 | air |  |
| 12 | 16.439 | 2.237 | 1.48749 / 70.45 | element 7 |
| 13 | -28.709 | 1.35 | air |  |
| 14 | 25.097 | 1.191 | 1.48749 / 70.45 | element 8 |
| 15 | 73.7 | d15 | air |  |
| 16 | -36.69 | 0.7 | 1.6968 / 55.46 | element 9 |
| 17 | 25.023 | 0.15 | 1.5342 / 41.73 | element 10 |
| 18 | 32.262 | d18 | air | asphere |
| 19 | 53.465 | 2.065 | 1.83441 / 37.28 | element 11, asphere |
| 20 | -254.71 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.115808 | -1.54598E-05 | -3.86239E-07 | 2.43671E-09 | -2.2579E-11 |
| 6 | 0 | -1.15409E-05 | 3.13049E-07 | -1.10584E-08 | -8.28589E-11 |
| 7 | 0 | -5.42719E-07 | 4.95889E-07 | -1.97757E-08 | 3.60147E-11 |
| 18 | 0.220221 | 1.0339E-04 | -9.9513E-07 | 1.28987E-09 | 1.71099E-11 |
| 19 | 0 | -7E-05 | 1.00132E-06 | -8.01953E-09 | -1.90801E-11 |
| 20 | 0 | -8.33942E-05 | 7.25326E-07 | -2.80393E-09 | -4.4259E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 28.2 | mm | 0.113 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
