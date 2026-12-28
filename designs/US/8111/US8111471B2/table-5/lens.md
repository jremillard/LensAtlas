# Miniature camera lens, 5 elements, 2.75 mm, f/2.88

- lens: US8111471B2/table-5
- source: US8111471B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and portable terminal". It has 5 elements and 6 aspheric surfaces. The focal length is 2.75 mm at
f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.863 | 0.248 | 1.514 / 58.1 | element 1, asphere |
| 2 | infinity | 0.3 | 1.6492 / 29.9 | stop |
| 3 | infinity | 0.05 | 1.514 / 58.1 | element 2 |
| 4 | 1.834 | 0.487 | air | asphere |
| 5 | -1.335 | 0.469 | 1.5264 / 53.8 | element 3, asphere |
| 6 | -1.294 | 0.419 | air | asphere |
| 7 | 1.846 | 0.067 | 1.54 / 33 | element 4, asphere |
| 8 | infinity | 0.3 | 1.474 / 56.4 |  |
| 9 | infinity | 0.148 | 1.514 / 58.1 | element 5 |
| 10 | 0.982 | 0.265 | air | asphere |
| 11 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.154509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.58311 | -5.4768E-02 | -1.4172E-01 | 1.4447E-01 | -1.037E+00 | 0 | 0 |
| 4 | 9.2173 | 7.923E-02 | 2.1572E-01 | -1.1343E+00 | 7.8484E+00 | 0 | 0 |
| 5 | 0.85946 | -5.1625E-01 | -3.9987E-01 | -3.0533E-01 | 4.1271E+00 | -3.7229E+01 | 9.3731E+01 |
| 6 | 1.2394 | -4.8765E-01 | 8.0583E-01 | -9.5975E-01 | 2.5339E-01 | 1.1278E+00 | 5.8523E-01 |
| 7 | -17.906 | -5.5729E-01 | 3.5754E-01 | -1.0052E-02 | -5.5453E-02 | 1.3631E-02 | 0 |
| 10 | -6.2139 | -1.947E-01 | 8.9227E-02 | -4.9374E-02 | 1.8147E-02 | -2.627E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.16 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, stop.
