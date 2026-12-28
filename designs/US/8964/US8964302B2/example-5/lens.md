# Zoom lens, 13 elements, 4.004 to 19.235 mm, f/3.8 to 5.8

- lens: US8964302B2/example-5
- source: US8964302B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.004 to 19.235
- f_number: 3.8 to 5.8
- half_field_deg: 44.05 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having zoom lens". It
has 13 elements and 10 aspheric surfaces. The focal length is 4.004 to 19.235 mm at f/3.8 to 5.8,
with a half field of 44.05 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.004 | 3.802 | 44.05 | 0.335 | 7.59 | 10.487 | 2.986 |
| 2 | 8.776 | 4.168 | 23.45 | 5.176 | 2.75 | 6.874 | 6.599 |
| 3 | 19.235 | 5.801 | 10.9 | 7.625 | 0.3 | 2 | 11.473 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.422 | 0.5 | 2.00069 / 25.46 | element 1 |
| 2 | 8.593 | 2 | air |  |
| 3 | infinity | 7.6 | 2.001 / 29.13 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 19.691 | 2.02 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -20.769 | 0.1 | air |  |
| 7 | 25.631 | 1.648 | 1.72903 / 54.04 | element 3 |
| 8 | -36.266 | d8 | air | asphere |
| 9 | -16.964 | 0.5 | 1.88202 / 37.22 | element 4, asphere |
| 10 | 5.451 | 0.822 | air | asphere |
| 11 | -15.802 | 0.4 | 1.91082 / 35.25 | element 5 |
| 12 | 8.428 | 1.199 | 1.94595 / 17.98 | element 6 |
| 13 | -27.327 | d13 | air |  |
| 14 | 10.662 | 1.12 | 1.59201 / 67.02 | element 7, asphere |
| 15 | -32.557 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 7.135 | 1.97 | 1.72903 / 54.04 | element 8, asphere |
| 18 | -77.858 | 0.4 | 1.84666 / 23.78 | element 9 |
| 19 | 12.71 | 0.5 | air |  |
| 20 | 10.154 | 1.5 | 1.497 / 81.61 | element 10 |
| 21 | -163.82 | d21 | air | asphere |
| 22 | -12.802 | 0.5 | 2.0033 / 28.27 | element 11 |
| 23 | 11.284 | 0.906 | air |  |
| 24 | 17.205 | 1.705 | 1.52559 / 56.46 | element 12, asphere |
| 25 | -13.447 | 2.3 | air |  |
| 26 | 13.106 | 2.37 | 1.51633 / 64.14 | element 13 |
| 27 | -16.204 | 1.4 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.5 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.0414E-04 | 4.2873E-08 | 4.3869E-08 | -3.3516E-10 |
| 8 | 0 | -9.0184E-05 | 8.8348E-07 | 4.8897E-09 | 2.3327E-10 |
| 9 | 0 | 2.8625E-04 | -2.096E-05 | 2.103E-06 | -4.2917E-08 |
| 10 | 0 | -7.8789E-04 | -5.8896E-05 | 7.2081E-06 | -2.9409E-07 |
| 14 | 0 | -3.3808E-05 | -8.6158E-05 | 1.6278E-05 | -1.0033E-06 |
| 15 | 0 | 1.9302E-04 | -8.2796E-05 | 1.5729E-05 | -1.0027E-06 |
| 17 | 0 | 1.6857E-04 | 3.6653E-06 | 3.6076E-07 | 2.7391E-10 |
| 21 | 0 | 1.3951E-03 | 3.0788E-05 | -1.2324E-07 | 1.4999E-07 |
| 24 | 0 | -2.9042E-04 | -7.2332E-06 | -8.0015E-07 | 3.8664E-08 |
| 27 | 0 | 4.1414E-04 | -1.6985E-05 | -3.7638E-07 | 9.811E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.004 | mm | 0.016 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.7675 | mm | 0.0111 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.05 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.776 | mm | 0.0351 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.767 | mm | 0.0111 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.235 | mm | 0.0769 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.7656 | mm | 0.0111 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
