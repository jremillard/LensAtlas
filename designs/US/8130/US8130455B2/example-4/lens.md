# Miniature camera lens, 4 elements, 3.57 mm, f/2.4

- lens: US8130455B2/example-4
- source: US8130455B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup unit, and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
3.57 mm at f/2.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.543 | 0.69 | 1.5447 / 56.2 | element 1, asphere |
| 3 | 80.645 | 0.11 | air | asphere |
| 4 | 5.054 | 0.37 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.793 | 0.58 | air | asphere |
| 6 | -14.858 | 0.81 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -1.218 | 0.39 | air | asphere |
| 8 | -4.176 | 0.4 | 1.5447 / 56.2 | element 4, asphere |
| 9 | 1.774 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.20989 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.35094 | -1.1263E-02 | 7.9305E-03 | 5.5558E-03 | 5.8712E-03 | 0 | 0 |
| 3 | 30 | 1.3368E-02 | 7.3622E-02 | 1.1057E-01 | -6.4125E-02 | 0 | 0 |
| 4 | 25.812 | -8.4316E-02 | 1.2465E-01 | -1.4103E-01 | 3.3267E-01 | -2.9113E-01 | 0 |
| 5 | -1.4526 | -6.6724E-03 | 1.0745E-01 | -1.9441E-01 | 3.4628E-01 | -1.9667E-01 | 0 |
| 6 | -11.191 | -2.1899E-02 | 6.1587E-03 | -2.949E-03 | 4.072E-03 | -6.4209E-03 | 0 |
| 7 | -4.6113 | -1.155E-01 | 8.1022E-02 | -2.3158E-02 | 1.5907E-02 | -6.1492E-03 | 0 |
| 8 | 1.2673 | -1.132E-01 | 7.5233E-02 | -6.3941E-03 | -4.3403E-03 | 1.2551E-03 | -1.0571E-04 |
| 9 | -13.449 | -1.0126E-01 | 4.4625E-02 | -1.5411E-02 | 3.0024E-03 | -1.9975E-04 | -4.983E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.21 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
