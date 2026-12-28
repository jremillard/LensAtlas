# Zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.51

- lens: US8786956B2/example-3
- source: US8786956B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.225 to 17.55
- f_number: 3.6 to 4.51
- half_field_deg: 49.54 to 31.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Advanced Layers, Inc. from the patent "Zoom lens system, imaging
optical device, and digital appliance". It has 10 elements and 3 aspheric surfaces. The focal length
is 9.225 to 17.55 mm at f/3.6 to 4.51, with a half field of 49.54 to 31.64 degrees. The table gives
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
| 1 | 9.225 | 3.6 | 49.536 | 23.155 | 2.732 | 3.958 | 2.000777 |
| 2 | 12.728 | 3.973 | 40.355 | 10.953 | 6.332 | 4.363 | 2.00013 |
| 3 | 17.55 | 4.506 | 31.643 | 2.214 | 11.042 | 5.191 | 1.999546 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180.801 | 2.6 | 1.8086 / 40.41 | element 1, asphere |
| 2 | 20.039 | 7.209 | air | asphere |
| 3 | -47.678 | 1.2 | 1.6968 / 55.48 | element 2 |
| 4 | 14.607 | 5.558 | air |  |
| 5 | 29.599 | 3.665 | 1.90366 / 31.31 | element 3 |
| 6 | 414.421 | d6 | air |  |
| 7 | 16.071 | 2.282 | 1.51823 / 58.96 | element 4 |
| 8 | -45.013 | 1.5 | air |  |
| 9 | infinity | 6.234 | air | stop |
| 10 | -12.029 | 1.4 | 1.834 / 37.35 | element 5 |
| 11 | -127.549 | 0.3 | air |  |
| 12 | 11.631 | 0.7 | 1.7725 / 49.65 | element 6 |
| 13 | 7.832 | 5.127 | 1.497 / 81.61 | element 7 |
| 14 | -13.83 | 0.3 | air |  |
| 15 | 78.034 | 1.5 | 1.58313 / 59.38 | element 8 |
| 16 | -892.044 | d16 | air | asphere |
| 17 | 36.655 | 0.8 | 1.91082 / 35.25 | element 9 |
| 18 | 19.197 | d18 | air |  |
| 19 | 33.893 | 2.448 | 1.48749 / 70.45 | element 10 |
| 20 | -3128.736 | 11 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2174E-04 | -9.26923E-07 | 4.5858E-09 | -1.36607E-11 | 2.20118E-14 | -1.45367E-17 |
| 2 | 0 | 1.16298E-04 | -4.63113E-07 | -8.54057E-09 | 1.15696E-10 | -6.03818E-13 | 1.11559E-15 |
| 16 | 0 | 1.81656E-04 | -3.48179E-07 | 6.53116E-08 | -1.73296E-09 | 1.46747E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.225 | mm | 0.0369 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.536 deg, position 1 | 9.636 | mm | 0.193 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.728 | mm | 0.0509 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.55 | mm | 0.0702 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
