# Miniature camera lens, 7 elements, 8.93 mm, f/2.8

- lens: US9146380B2/example-6
- source: US9146380B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.93
- f_number: 2.8
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 8.93 mm at f/2.8, with a half field of 33.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.683 | 0.853 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -51.133 | 0.069 | air | asphere |
| 3 | infinity | 0.111 | air | stop |
| 4 | 7.88 | 0.299 | 1.6355 / 24 | element 2, asphere |
| 5 | 3.682 | 0.07 | air | asphere |
| 6 | 4.594 | 0.877 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -11.902 | 1.028 | air | asphere |
| 8 | -3.035 | 0.655 | 1.6355 / 24 | element 4, asphere |
| 9 | -2.802 | 0.03 | air | asphere |
| 10 | -42.999 | 0.298 | 1.6355 / 24 | element 5, asphere |
| 11 | 14.098 | 0.331 | air | asphere |
| 12 | 9.201 | 1.328 | 1.5346 / 56.1 | element 6, asphere |
| 13 | 7.097 | 0.449 | air | asphere |
| 14 | 12.009 | 1.771 | 1.5346 / 56.1 | element 7, asphere |
| 15 | 4.382 | 0.44 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.782E-03 | -1.177E-03 | -1.175E-04 | 4.13E-05 | 3.467E-06 | -1.766E-06 | -9.763E-08 |
| 2 | 0 | 1.01E-02 | -1.413E-02 | 5.073E-03 | -9.946E-04 | 8.088E-05 | -3.474E-06 | 2.959E-07 |
| 4 | 0 | 1.775E-02 | -2.06E-02 | 7.347E-03 | -1.405E-03 | 8.285E-05 | 2.845E-07 | -1.14E-06 |
| 5 | 0 | 4.923E-03 | -1.347E-02 | 3.69E-03 | -3.028E-04 | -5.945E-05 | -1.046E-05 | 3.13E-06 |
| 6 | 0 | 5.43E-03 | -3.288E-03 | 1.168E-03 | -6.284E-05 | -1.431E-05 | 1.804E-06 | 3.837E-08 |
| 7 | 0 | -3.444E-03 | 3.905E-04 | 7.971E-04 | -4.552E-04 | 8.34E-05 | 1.51E-05 | -4.234E-06 |
| 8 | 0 | -8.809E-03 | 1.883E-03 | 1.021E-04 | -2.569E-04 | -2.58E-06 | 1.061E-07 | 2.437E-06 |
| 9 | 0 | -6.076E-03 | 1.39E-03 | -5.22E-05 | 1.206E-05 | -3.014E-05 | -1.892E-06 | 1.631E-06 |
| 10 | 0 | -8.118E-03 | -9.568E-04 | -6.6E-07 | 7.759E-06 | 1.983E-07 | 1.37E-06 | 1.286E-07 |
| 11 | 0 | -1.04E-02 | -4.846E-04 | 1.569E-04 | 4.655E-06 | 7.814E-07 | 5.787E-08 | -3.112E-09 |
| 12 | 0 | -1.719E-02 | 3.869E-04 | -7.549E-05 | -3.876E-06 | -6.834E-07 | -2.606E-08 | -3.026E-09 |
| 13 | 0 | -1.312E-02 | 1.113E-04 | 1.496E-05 | -2.63E-06 | -9.533E-08 | 2.912E-09 | 3.249E-10 |
| 14 | 0 | -2.466E-02 | 1.435E-03 | -2.603E-05 | -7.716E-07 | 3.384E-09 | 3.45E-10 | 2.218E-10 |
| 15 | -10.832 | -8.158E-03 | 4.589E-04 | -1.305E-05 | 1.129E-07 | 1.019E-08 | -5.212E-10 | 6.303E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.93 | mm | 0.0357 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
