# Zoom lens, 10 elements, 5.869 to 17.396 mm, f/2.43 to 4.5

- lens: US10031322B2/example-10
- source: US10031322B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.869 to 17.396
- f_number: 2.43 to 4.5
- half_field_deg: 30.7 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Electronic image pickup system". It has 10
elements and 3 aspheric surfaces. The focal length is 5.869 to 17.396 mm at f/2.43 to 4.5, with a
half field of 30.7 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 | d20 |
|---|---|---|---|---|---|---|
| 1 | 5.86879 | 2.434 | 30.7 | 17.88781 | 1.2 | 3.14136 |
| 2 | 9.99877 | 3.214 | 17.9 | 8.41716 | 6.81663 | 7.01231 |
| 3 | 17.39648 | 4.5 | 10.5 | 2 | 3.5 | 16.74709 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.8917 | 1 | 1.741 / 52.64 | element 1 |
| 2 | 8.0792 | 2.376 | air |  |
| 3 | infinity | 5.24 | 1.804 / 46.57 |  |
| 4 | infinity | 5.0006 | 1.804 / 46.57 |  |
| 5 | infinity | 0.2922 | air |  |
| 6 | 300 | 1 | 1.7432 / 49.34 | element 2 |
| 7 | 14.5213 | 0.1 | air | asphere |
| 8 | 14.5896 | 1.7517 | 1.84666 / 23.78 | element 3 |
| 9 | 64.9869 | d9 | air |  |
| 10 | infinity | 0.6 | air | stop |
| 11 | 33.4595 | 1.8985 | 1.618 / 63.33 | element 4 |
| 12 | -11.1499 | 0.7 | 1.80518 / 25.42 | element 5 |
| 13 | -20.0542 | d13 | air |  |
| 14 | 10.2987 | 2.0299 | 1.48749 / 70.23 | element 6, asphere |
| 15 | 18890 | 0.1 | air |  |
| 16 | 19.8062 | 4.5045 | 1.84666 / 23.78 | element 7 |
| 17 | 9.7836 | 0.2 | air |  |
| 18 | 11.2175 | 1.7598 | 1.72916 / 54.68 | element 8 |
| 19 | -51.5183 | 0.7 | 1.53172 / 48.84 | element 9 |
| 20 | 5.543 | d20 | air |  |
| 21 | -23.0137 | 1.9685 | 1.58913 / 61.14 | element 10, asphere |
| 22 | -7.0933 | 1 | air |  |
| 23 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 25 | infinity | 0.8 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 27 | infinity | 1.0106 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -8.058E-05 | 7.6927E-07 | -2.7173E-08 |
| 14 | 0 | -1.1033E-04 | -1.4285E-08 | -1.8629E-08 |
| 21 | 0 | -8.5891E-04 | 1.0215E-05 | -3.2143E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.86879 | mm | 0.0235 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 9.99877 | mm | 0.04 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 17.39648 | mm | 0.0696 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
