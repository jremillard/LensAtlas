# Telephoto lens, 18 elements, 391.993 mm, f/4.07

- lens: US10241306B2/example-7
- source: US10241306B2
- example: Example 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.993
- f_number: 4.07
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 18 elements and one aspheric surface. The focal length is 391.993 mm at
f/4.07, with a half field of 1.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.04 | 11 | 1.48749 / 70.23 | element 1 |
| 2 | 999.794 | 47.274 | air |  |
| 3 | 73.569 | 14.711 | 1.497 / 81.61 | element 2 |
| 4 | 335.054 | 23.909 | air |  |
| 5 | 156.055 | 3.2 | 1.6968 / 55.53 | element 3 |
| 6 | 43.325 | 14.083 | 1.437 / 95.1 | element 4 |
| 7 | 289.382 | 1.115 | air |  |
| 8 | 74.512 | 12.006 | 1.497 / 81.61 | element 5 |
| 9 | -120.52 | 2.8 | 1.7725 / 49.6 | element 6 |
| 10 | 74.646 | 36.356 | air |  |
| 11 | 84.036 | 6.051 | 1.58267 / 46.42 | element 7 |
| 12 | -640.863 | 13.5 | air |  |
| 13 | infinity | 19 | air | stop |
| 14 | -216.858 | 2.2 | 1.63493 / 23.9 | element 8 |
| 15 | -61.068 | 0.395 | air |  |
| 16 | -54.861 | 1 | 1.53071 / 55.69 | element 9 |
| 17 | 29.841 | 29.045 | air | asphere |
| 18 | 28.827 | 1 | 1.8081 / 22.76 | element 10 |
| 19 | 21.247 | 5.809 | 1.48749 / 70.23 | element 11 |
| 20 | -159.14 | 3.6 | air |  |
| 21 | 533.374 | 3.6 | 1.8081 / 22.76 | element 12 |
| 22 | -38.8 | 0.9 | 1.6968 / 55.53 | element 13 |
| 23 | 29.423 | 3.49 | air |  |
| 24 | -59.334 | 0.9 | 1.7725 / 49.6 | element 14 |
| 25 | 73.393 | 3.3 | air |  |
| 26 | 64.162 | 6.5 | 1.61293 / 37 | element 15 |
| 27 | -36.886 | 2.5 | 1.8081 / 22.76 | element 16 |
| 28 | -62.001 | 3.663 | air |  |
| 29 | 52.8 | 9 | 1.65412 / 39.68 | element 17 |
| 30 | -38.248 | 2.5 | 1.8081 / 22.76 | element 18 |
| 31 | -178.24 | 39.125659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -2.3853E-06 | -3.7627E-09 | 1.6575E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.993 | mm | 1.57 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.122 | mm | 0.196 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
