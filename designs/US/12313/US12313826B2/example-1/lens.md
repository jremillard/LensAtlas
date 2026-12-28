# Wide-angle lens, 13 elements, 18.427 mm, f/2.92

- lens: US12313826B2/example-1
- source: US12313826B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.427
- f_number: 2.92
- half_field_deg: 50.39
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon Corporation from the patent "Optical system, optical apparatus and method
for manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 13 elements and one aspheric surface. The focal
length is 18.427 mm at f/2.92, with a half field of 50.39 degrees.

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
- Half field: 50.3925 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.3402 | 1.8 | 1.84042 / 43.34 | element 1 |
| 2 | 25.8235 | 4 | air |  |
| 3 | 37.4875 | 6.9 | 1.6516 / 58.54 | element 2 |
| 4 | 363.4633 | 0.1 | air |  |
| 5 | 22.642 | 1.3 | 1.79668 / 45.37 | element 3 |
| 6 | 12.3983 | 3.9 | air |  |
| 7 | 31.6092 | 1.15 | 1.62731 / 59.3 | element 4 |
| 8 | 13.9537 | 2.5 | air |  |
| 9 | 45.7185 | 1 | 1.62041 / 60.12 | element 5 |
| 10 | 9.1338 | 3 | 1.59507 / 35.51 | element 6 |
| 11 | 15.1245 | 1 | air |  |
| 12 | 23.5684 | 12.3 | 1.69911 / 27.83 | element 7 |
| 13 | -23.3878 | 0.7 | air |  |
| 14 | infinity | 1.85 | air | stop |
| 15 | -38.6792 | 4 | 1.62588 / 35.7 | element 8 |
| 16 | -13.6132 | 1.2 | 1.86074 / 23.01 | element 9 |
| 17 | 72.7558 | 1 | air |  |
| 18 | 78.2777 | 3.4 | 1.66755 / 41.96 | element 10 |
| 19 | -15.394 | 3.681 | air |  |
| 20 | -33.1936 | 2 | 1.5168 / 64.12 | element 11 |
| 21 | -30.0403 | 1.2 | air | asphere |
| 22 | -26.8195 | 5 | 1.59319 / 67.87 | element 12 |
| 23 | -13.5397 | 1.8 | 1.86074 / 23.01 | element 13 |
| 24 | -16.6014 | 37.76869 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | 5.091E-05 | 1.258E-07 | -9.225E-10 | 5.533E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.427 | mm | 0.0737 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.769 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.3925 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
