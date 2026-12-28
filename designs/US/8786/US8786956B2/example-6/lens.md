# Zoom lens, 11 elements, 9.225 to 17.55 mm, f/3.68 to 4.63

- lens: US8786956B2/example-6
- source: US8786956B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.225 to 17.55
- f_number: 3.68 to 4.63
- half_field_deg: 49.54 to 31.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Advanced Layers, Inc. from the patent "Zoom lens system, imaging
optical device, and digital appliance". It has 11 elements and 3 aspheric surfaces. The focal length
is 9.225 to 17.55 mm at f/3.68 to 4.63, with a half field of 49.54 to 31.64 degrees. The table gives
3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9.225 | 3.683 | 49.536 | 25.187 | 1.6 | 3.659 | 1.999132 |
| 2 | 12.728 | 4.032 | 40.355 | 11.893 | 5.14 | 4.058 | 1.998195 |
| 3 | 17.55 | 4.627 | 31.643 | 2.238 | 9.983 | 4.523 | 2.000042 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.28 | 2.6 | 1.8086 / 40.41 | element 1, asphere |
| 2 | 20.155 | 7.517 | air | asphere |
| 3 | -43.716 | 1.465 | 1.713 / 53.93 | element 2 |
| 4 | 16.18 | 6.136 | air |  |
| 5 | 34.034 | 3.369 | 1.90366 / 31.31 | element 3 |
| 6 | 1351.019 | d6 | air |  |
| 7 | 14.251 | 1.604 | 1.84666 / 23.78 | element 4 |
| 8 | 10.891 | 2.514 | 1.56732 / 42.85 | element 5 |
| 9 | -61.652 | 4.61 | air |  |
| 10 | infinity | 2.927 | air | stop |
| 11 | -11.716 | 1.401 | 1.8061 / 33.27 | element 6 |
| 12 | -56.007 | 0.3 | air |  |
| 13 | 15.119 | 0.7 | 1.8042 / 46.49 | element 7 |
| 14 | 9.318 | 5.696 | 1.497 / 81.61 | element 8 |
| 15 | -14.974 | 0.3 | air |  |
| 16 | 40.825 | 2.398 | 1.58913 / 61.24 | element 9 |
| 17 | -6110.533 | d17 | air | asphere |
| 18 | 62.421 | 0.8 | 1.83481 / 42.72 | element 10 |
| 19 | 18.031 | d19 | air |  |
| 20 | 28.631 | 3.292 | 1.5168 / 64.2 | element 11 |
| 21 | -108.15 | 11.5 | air |  |
| 22 | infinity | 3 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.37135E-05 | -2.416E-07 | 7.43044E-10 | -2.0392E-12 | 3.77698E-15 | -2.28613E-18 |
| 2 | 0 | 4.57346E-05 | -8.96849E-09 | -1.02295E-09 | -2.21792E-12 | 5.78397E-15 | 2.45468E-17 |
| 17 | 0 | 1.04588E-04 | -1.28452E-07 | 1.23395E-09 | 2.93656E-11 | -2.11194E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.225 | mm | 0.0369 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.536 deg, position 1 | 9.633 | mm | 0.193 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 12.728 | mm | 0.0509 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 17.55 | mm | 0.0702 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
