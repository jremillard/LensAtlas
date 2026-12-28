# Zoom lens, 9 elements, 5.17 to 24.37 mm, f/3.93 to 6.06

- lens: US8253845B2/example-6
- source: US8253845B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 24.37
- f_number: 3.93 to 6.06
- half_field_deg: 41.25 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujifilm Corporation from the patent "Zoom lens and imaging apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 5.17 to 24.37 mm at f/3.93 to 6.06, with a
half field of 41.25 to 8.75 degrees. The table gives 3 positions.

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
| 1 | 5.17 | 3.93 | 41.25 | 0.3 | 9.375 | 3.772 | 2.981 | 0.006818 |
| 2 | 11.23 | 4.66 | 19 | 5.341 | 2.968 | 3.372 | 5.911 | 0.016926 |
| 3 | 24.37 | 6.06 | 8.75 | 10.917 | 0.73 | 10.595 | 3.369 | 0.031877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.506 | 0.63 | 1.94595 / 17.98 | element 1 |
| 2 | 14.9504 | 2.31 | 1.83481 / 42.71 | element 2 |
| 3 | -938.1489 | d3 | air |  |
| 4 | 986.9091 | 0.54 | 1.883 / 40.76 | element 3 |
| 5 | 4.8417 | 1.65 | air |  |
| 6 | 113.4935 | 0.51 | 1.883 / 40.76 | element 4 |
| 7 | 9.7605 | 0.13 | air |  |
| 8 | 6.8766 | 1.95 | 1.92286 / 20.88 | element 5 |
| 9 | 30.108 | d9 | air |  |
| 10 | infinity | 0.8 | air | stop |
| 11 | 3.5538 | 3.02 | 1.62041 / 60.29 | element 6 |
| 12 | -9.531 | 0.6 | 1.92 / 21.55 | element 7 |
| 13 | 39.7011 | 0.2 | air |  |
| 14 | 5.3459 | 0.89 | 1.56865 / 58.62 | element 8, asphere |
| 15 | 3.3722 | d15 | air | asphere |
| 16 | 8.9999 | 1.8 | 1.60934 / 47.74 | element 9 |
| 17 | 40 | d17 | air |  |
| 18 | infinity | 0.85 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -4.61387787 | 8.13204378E-04 | -5.53037663E-03 | -4.64110812E-03 | 8.727209E-04 | -2.58331158E-04 | -3.06479538E-04 | 9.77868234E-05 |
| 15 | -0.90248406 | 2.02614939E-03 | -4.44681983E-03 | 7.28542019E-04 | -3.8814689E-03 | 1.72529579E-03 | 4.16028769E-04 | -5.95600076E-04 |

| surface | A10 |
|---|---|
| 14 | -7.21253379E-06 |
| 15 | 1.59494294E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 11.23 | mm | 0.0449 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 24.37 | mm | 0.0975 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
