# Camera lens, 11 elements, 10.3 mm, f/3.57

- lens: US8934176B2/example-3
- source: US8934176B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.3
- f_number: 3.57
- half_field_deg: 38.73
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 11 elements and 4 aspheric surfaces. The focal length is 10.3
mm at f/3.57, with a half field of 38.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.725 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4021 | 1.3 | 1.85135 / 40.1 | element 1 |
| 2 | 9.466 | 5.19 | air | asphere |
| 3 | 106.6621 | 1 | 1.883 / 40.76 | element 2 |
| 4 | 12.492 | 1.75 | air |  |
| 5 | 18.3528 | 1.77 | 1.84666 / 23.78 | element 3 |
| 6 | 28.948 | 0.65 | air |  |
| 7 | 17.1399 | 2.08 | 1.80809 / 22.79 | element 4 |
| 8 | 32.7787 | 22.2705 | air |  |
| 9 | 15.0062 | 0.8 | 1.83441 / 37.28 | element 5, asphere |
| 10 | 9.931 | 1.7 | 1.741 / 52.67 | element 6 |
| 11 | 36.5917 | 4.237 | air |  |
| 12 | 20.2806 | 1.24 | 1.58913 / 61.25 | element 7, asphere |
| 13 | 519.9944 | 0.8 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 33.1718 | 2.09 | 1.6172 / 54.01 | element 8 |
| 16 | -13.7 | 1 | 1.74077 / 27.78 | element 9 |
| 17 | -47.2996 | 0.81 | air |  |
| 18 | infinity | 1 | air |  |
| 19 | -12.0144 | 0.8 | 1.834 / 37.16 | element 10 |
| 20 | 10.7146 | 3.37 | 1.73077 / 40.5 | element 11 |
| 21 | -14.3627 | 19.735182 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.8688 | 2.2426E-04 | -1.1858E-07 | 2.0865E-09 | 0 |
| 9 | 0.5382 | -4.3414E-05 | 1.8507E-08 | -3.1873E-08 | 9.2225E-10 |
| 12 | 0 | 6.9511E-05 | 8.0932E-07 | -2.7525E-09 | 0 |
| 21 | 0 | 7.5377E-05 | 6.6313E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 19.7396 | mm | 0.079 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.725 deg | 7.962 | mm | 0.159 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
