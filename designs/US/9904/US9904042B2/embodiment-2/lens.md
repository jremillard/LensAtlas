# Zoom lens, 13 elements, 3.71 to 207.667 mm, f/2.9 to 6.1

- lens: US9904042B2/embodiment-2
- source: US9904042B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 207.667
- f_number: 2.9 to 6.1
- half_field_deg: 47.59 to 1.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device and camera". It has 13 elements and 5 aspheric surfaces. The focal length is
3.71 to 207.667 mm at f/2.9 to 6.1, with a half field of 47.59 to 1.07 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.7099 | 2.90017 | 47.5874 | 0.5 | 38 | 1.7974 | 2.0026 | 2 | 4.9383 | 0.872461 |
| 2 | 27.7639 | 5.35598 | 7.8566 | 38 | 9.5098 | 14.6317 | 8.0931 | 5 | 1.3142 | 0.874691 |
| 3 | 207.667 | 6.09833 | 1.0678 | 65.6266 | 1.5 | 23.2941 | 2.9963 | 16.9543 | 1 | 0.8319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.4508 | 1.35 | 1.8061 / 33.3 | element 1 |
| 2 | 50.9058 | 0.01 | 1.56732 / 42.8 |  |
| 3 | 50.9058 | 4.8262 | 1.497 / 81.6 | element 2 |
| 4 | -543.0874 | 0.2 | air |  |
| 5 | 46.8261 | 3.4608 | 1.59282 / 68.6 | element 3 |
| 6 | 152.6114 | d6 | air |  |
| 7 | 133.5365 | 0.7 | 1.8042 / 46.5 | element 4 |
| 8 | 8.4934 | 5.8115 | air |  |
| 9 | -13.8364 | 0.7 | 1.772 / 50 | element 5, asphere |
| 10 | 63.8311 | 0.4206 | air | asphere |
| 11 | 29.3574 | 1.9542 | 1.94595 / 18 | element 6 |
| 12 | -70.1578 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 11.4905 | 2.1537 | 1.62041 / 60.3 | element 7 |
| 15 | 100 | 4.0384 | air |  |
| 16 | 15.4689 | 3.4435 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -11.0751 | 0.01 | 1.56732 / 42.8 |  |
| 18 | -11.0751 | 0.5 | 1.8061 / 33.3 | element 9 |
| 19 | 17.0228 | 0.9652 | air |  |
| 20 | 361.7592 | 1.7625 | 1.5441 / 56.1 | element 10 |
| 21 | -14.3037 | d21 | air |  |
| 22 | 17.3151 | 1.1123 | 1.5441 / 56.1 | element 11 |
| 23 | 82.7879 | d23 | air |  |
| 24 | -27.7067 | 0.5 | 1.497 / 81.6 | element 12 |
| 25 | 12.2595 | d25 | air |  |
| 26 | 26.3322 | 2.56 | 1.5441 / 56.1 | element 13, asphere |
| 27 | -10.8175 | d27 | air | asphere |
| 28 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.43019E-04 | 2.7447E-06 | -7.80981E-08 | 5.36677E-10 |
| 10 | 0 | 1.29417E-04 | 7.19533E-07 | -5.80983E-08 | 4.77012E-10 |
| 16 | 0 | -1.56386E-04 | -7.8842E-07 | 1.88743E-09 | -2.53388E-10 |
| 26 | 0 | -4.14955E-04 | 1.61134E-05 | -2.07107E-07 | 4.36533E-09 |
| 27 | 0 | -1.54889E-04 | 1.99095E-05 | -1.0251E-07 | -6.16053E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7099 | mm | 0.0148 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.8725 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.5874 deg, position 1 | 3.408 | mm | 0.0682 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 27.7639 | mm | 0.111 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87502 | mm | 0.0139 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 207.667 | mm | 0.831 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.83536 | mm | 0.104 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: which surfaces belong
  to an element.
- The 0.01 mm layers (n 1.56732) at surfaces 2 and 17 are cement, not lenses.
