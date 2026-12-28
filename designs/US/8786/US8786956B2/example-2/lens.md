# Zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.63

- lens: US8786956B2/example-2
- source: US8786956B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.225 to 17.55
- f_number: 3.6 to 4.63
- half_field_deg: 49.54 to 31.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Advanced Layers, Inc. from the patent "Zoom lens system, imaging
optical device, and digital appliance". It has 10 elements and 3 aspheric surfaces. The focal length
is 9.225 to 17.55 mm at f/3.6 to 4.63, with a half field of 49.54 to 31.64 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 9.225 | 3.6 | 49.536 | 23.261 | 1.672 | 3.216 | 1.999321 |
| 2 | 12.728 | 3.966 | 40.355 | 10.827 | 3.333 | 5.845 | 1.997568 |
| 3 | 17.55 | 4.627 | 31.643 | 2.214 | 5.147 | 10.151 | 1.9986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.554 | 2.6 | 1.8086 / 40.41 | element 1, asphere |
| 2 | 22.517 | 6.957 | air | asphere |
| 3 | -60.873 | 1.2 | 1.6968 / 55.48 | element 2 |
| 4 | 15.232 | 8.232 | air |  |
| 5 | 35.536 | 2.139 | 1.90366 / 31.31 | element 3 |
| 6 | 141.629 | d6 | air |  |
| 7 | 13.966 | 2.224 | 1.51823 / 58.96 | element 4 |
| 8 | -128.31 | 1.5 | air |  |
| 9 | infinity | 7.567 | air | stop |
| 10 | -11.663 | 1.887 | 1.834 / 37.35 | element 5 |
| 11 | -32.179 | 0.3 | air |  |
| 12 | 12.092 | 0.7 | 1.7725 / 49.65 | element 6 |
| 13 | 7.757 | 4.518 | 1.497 / 81.61 | element 7 |
| 14 | -17.599 | 0.3 | air |  |
| 15 | 28.878 | 1.5 | 1.58313 / 59.38 | element 8 |
| 16 | -456.367 | d16 | air | asphere |
| 17 | 328.981 | 0.8 | 1.91082 / 35.25 | element 9 |
| 18 | 16.445 | d18 | air |  |
| 19 | 32.73 | 3.427 | 1.48749 / 70.45 | element 10 |
| 20 | -60.808 | 11 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0214E-04 | -6.00174E-07 | 2.2442E-09 | -4.809E-12 | 5.20313E-15 | -1.79087E-18 |
| 2 | 0 | 9.78982E-05 | -2.21671E-07 | -5.66777E-09 | 5.44982E-11 | -2.12181E-13 | 2.91501E-16 |
| 16 | 0 | 1.61619E-04 | -1.25844E-06 | 6.42395E-08 | -2.13844E-09 | 1.94869E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.225 | mm | 0.0369 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.536 deg, position 1 | 9.624 | mm | 0.192 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.728 | mm | 0.0509 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 17.55 | mm | 0.0702 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
