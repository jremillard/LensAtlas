# Camera lens, 8 elements, 23.45 mm, f/2.05

- lens: US8587880B2/example-5
- source: US8587880B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.45
- f_number: 2.05
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Small-size wide angle lens and camera
including the lens". It has 8 elements and 2 aspheric surfaces. The focal length is 23.45 mm at
f/2.05, with a half field of 31.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.42 | 0.91 | 1.84666 / 23.8 | element 1 |
| 2 | 7.329 | 2.76 | 1.883 / 40.8 | element 2 |
| 3 | 13.04 | 1.3 | air |  |
| 4 | infinity | 1.25 | air | stop |
| 5 | 15.81 | 1.7 | 1.83481 / 42.7 | element 3 |
| 6 | 23.25 | 1.32 | air |  |
| 7 | -16.9 | 0.91 | 1.5927 / 35.3 | element 4 |
| 8 | 11.56 | 4.96 | 1.883 / 40.8 | element 5 |
| 9 | -18.04 | 0.5 | air |  |
| 10 | 888.56 | 2.5 | 1.6935 / 53.2 | element 6, asphere |
| 11 | 24.99 | 3.72 | air | asphere |
| 12 | -12.5 | 1.1 | 1.92286 / 18.9 | element 7 |
| 13 | -20.56 | 0.2 | air |  |
| 14 | 42.06 | 3.17 | 1.883 / 40.8 | element 8 |
| 15 | 615.4 | 2.8 | air |  |
| 16 | infinity | 2.33 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.715617 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1 | -3.3901719E-04 | -2.742077E-04 | -1.2706151E-04 | 2.8192771E-05 | -2.574088E-06 | -1.0321955E-07 | 7.4809013E-09 |
| 11 | -1 | -1.083455E-03 | 1.388129E-03 | -1.4949587E-03 | 6.8663603E-04 | -1.7544353E-04 | 2.2965022E-05 | -1.2476081E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 1.8672494E-09 | 2.0288672E-10 | 9.3873155E-12 | -1.281268E-12 | -3.6673512E-13 | -5.2833973E-14 | -4.6366043E-15 |
| 11 | 1.7590763E-07 | -6.3143435E-08 | 5.2070299E-09 | 6.6798868E-10 | -9.4591369E-11 | -3.2258211E-12 | 5.9831308E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | -9.4532187E-17 | 8.8707068E-17 | 2.3868544E-17 | -9.7150531E-19 |
| 11 | 2.3277621E-14 | -1.1840302E-15 | -3.5026E-16 | 1.8860737E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.45 | mm | 0.0938 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.04 | mm | 0.0202 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.3 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
