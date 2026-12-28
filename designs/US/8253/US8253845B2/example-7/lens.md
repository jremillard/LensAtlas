# Zoom lens, 9 elements, 5.17 to 24.37 mm, f/3.88 to 6.02

- lens: US8253845B2/example-7
- source: US8253845B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 24.37
- f_number: 3.88 to 6.02
- half_field_deg: 41.3 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 5.17 to 24.37 mm at f/3.88 to 6.02, with a
half field of 41.3 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.88 | 41.3 | 0.3 | 9.334 | 3.565 | 3.163 | 0.001069 |
| 2 | 11.23 | 4.6 | 19.05 | 5.591 | 3.047 | 3.729 | 5.575 | 0.00089 |
| 3 | 24.37 | 6.02 | 8.75 | 10.908 | 0.637 | 10.769 | 3.2 | -0.000177 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.0224 | 0.63 | 1.94595 / 17.98 | element 1 |
| 2 | 14.9504 | 2.26 | 1.83481 / 42.71 | element 2 |
| 3 | -9141882.8007 | d3 | air |  |
| 4 | 326.0838 | 0.54 | 1.90366 / 31.32 | element 3 |
| 5 | 4.8815 | 1.65 | air |  |
| 6 | 15909143.7977 | 0.51 | 1.834 / 37.16 | element 4 |
| 7 | 9.4517 | 0.1 | air |  |
| 8 | 7.0135 | 1.95 | 1.94595 / 17.98 | element 5 |
| 9 | 40.6066 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 3.5549 | 3.02 | 1.618 / 63.33 | element 6 |
| 12 | -12.2971 | 0.62 | 1.92286 / 20.88 | element 7 |
| 13 | 27.8463 | 0.2 | air |  |
| 14 | 5.7258 | 0.89 | 1.56865 / 58.62 | element 8, asphere |
| 15 | 3.6062 | d15 | air | asphere |
| 16 | 8.9999 | 1.8 | 1.6391 / 59.54 | element 9 |
| 17 | 40 | d17 | air |  |
| 18 | infinity | 0.85 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -4.87823989 | 3.72886064E-04 | -5.61876746E-03 | -4.64166188E-03 | 8.72719367E-04 | -2.58331159E-04 | -3.06479538E-04 | 9.77868234E-05 |
| 15 | -0.71673312 | 1.37004142E-03 | -4.36019085E-03 | 7.28158E-04 | -3.88147537E-03 | 1.72529574E-03 | 4.16028769E-04 | -5.95600076E-04 |

| surface | A10 |
|---|---|
| 14 | -7.21253379E-06 |
| 15 | 1.59494294E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 11.23 | mm | 0.0449 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 24.37 | mm | 0.0975 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
