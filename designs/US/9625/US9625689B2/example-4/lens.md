# Camera lens, 15 elements, 24.7 mm, f/1.44

- lens: US9625689B2/example-4
- source: US9625689B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.7
- f_number: 1.44
- half_field_deg: 41.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus equipped
therewith, and method for manufacturing optical system". It has 15 elements and 2 aspheric surfaces.
The focal length is 24.7 mm at f/1.44, with a half field of 41.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.26 | 2.4 | 1.741 / 52.67 | element 1 |
| 2 | 28.526 | 11.93 | air |  |
| 3 | 8844.268 | 2.1 | 1.7725 / 49.6 | element 2 |
| 4 | 50.722 | 0.2 | 1.55389 / 38.09 | element 3 |
| 5 | 41.921 | 12.5 | air | asphere |
| 6 | 298.509 | 2.27 | 1.7552 / 27.58 | element 4 |
| 7 | 88.204 | 7.5 | 1.74397 / 44.85 | element 5 |
| 8 | -82.134 | 0.2 | air |  |
| 9 | 62.241 | 5.5 | 1.7725 / 49.61 | element 6 |
| 10 | -737.077 | 5 | air |  |
| 11 | -96.957 | 1.3 | 1.58313 / 59.38 | element 7 |
| 12 | 44.004 | 3.72 | 1.834 / 37.16 | element 8 |
| 13 | 128.781 | 6.3 | air |  |
| 14 | 47.455 | 3.03 | 1.6968 / 55.52 | element 9 |
| 15 | 90.837 | 0.2 | air |  |
| 16 | 33.07 | 5.62 | 1.68692 / 55 | element 10 |
| 17 | -440.765 | 0.2 | air |  |
| 18 | 66.442 | 1.3 | 1.6398 / 34.56 | element 11 |
| 19 | 23.078 | 5 | air |  |
| 20 | infinity | 8.45 | air | stop |
| 21 | -20.977 | 1.3 | 1.78472 / 25.68 | element 12 |
| 22 | 51.753 | 4.09 | 1.7725 / 49.6 | element 13 |
| 23 | -48.262 | 1.07 | air | asphere |
| 24 | 362.304 | 5.96 | 1.741 / 52.67 | element 14 |
| 25 | -34.691 | 0.2 | air |  |
| 26 | -49.773 | 4.51 | 1.7725 / 49.61 | element 15 |
| 27 | -28.781 | 31.464394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.9584 | -3.0161E-06 | -1.3095E-10 | -1.5079E-12 |
| 23 | -24.2087 | -6.2104E-06 | 1.0163E-07 | -1.8157E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7 | mm | 0.0988 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 31.47 | mm | 0.126 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.85 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
