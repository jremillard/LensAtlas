# Miniature camera lens, 5 elements, 3.77 mm, f/2.22

- lens: US8867150B2/example-1
- source: US8867150B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.22
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.77 mm at f/2.22.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.138 | 0.63 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -8.816 | 0 | air | asphere |
| 3 | infinity | 0.09 | air | stop |
| 4 | 3.378 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.519 | 0.36 | air | asphere |
| 6 | 5.455 | 0.55 | 1.5447 / 56.2 | element 3, asphere |
| 7 | 16.129 | 0.39 | air | asphere |
| 8 | -5.461 | 0.74 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.097 | 0.05 | air | asphere |
| 10 | 18.556 | 0.74 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.126 | 0.7 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.296334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.28388 | -1.1429E-02 | 5.8394E-03 | -3.0635E-02 | 2.5844E-02 | -1.1762E-02 | -2.489E-03 |
| 2 | 29.247 | -2.4343E-02 | 1.654E-01 | -3.5209E-01 | 3.842E-01 | -2.6046E-01 | 7.7919E-02 |
| 4 | -29.353 | -5.8267E-02 | 2.7269E-01 | -3.9392E-01 | 2.2595E-01 | -4.2192E-02 | -5.1043E-04 |
| 5 | -5.5718 | -7.1904E-03 | 1.558E-01 | -1.4089E-01 | 2.8229E-02 | -3.2553E-02 | 3.8484E-02 |
| 6 | 22.272 | -1.0217E-01 | -1.3167E-02 | 9.97E-02 | -1.4042E-01 | 1.2255E-01 | -5.0937E-02 |
| 7 | -95.653 | -6.1924E-02 | 1.3566E-02 | -3.5274E-02 | 2.0141E-02 | 6.4892E-03 | -3.1555E-03 |
| 8 | 10.552 | 1.495E-02 | 8.2129E-03 | -1.2281E-02 | -2.6695E-03 | 4.4153E-03 | -6.8681E-04 |
| 9 | -3.9323 | -7.0567E-02 | 4.9341E-02 | -4.2386E-03 | -2.0788E-05 | -9.1338E-04 | 1.8678E-04 |
| 10 | 7.9799 | -1.1271E-01 | 3.5926E-02 | -8.1251E-04 | -1.2071E-03 | 1.8687E-04 | -8.0839E-06 |
| 11 | -6.0657 | -6.2302E-02 | 1.8921E-02 | -4.4435E-03 | 5.3983E-04 | -2.3945E-05 | -6.1553E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 2.872 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
