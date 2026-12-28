# Camera lens, 4 elements, 2.93 mm, f/2.88

- lens: US7821725B2/example-2
- source: US7821725B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image pickup
apparatus and mobile terminal". It has 4 elements and 4 aspheric surfaces. The focal length is 2.93
mm at f/2.88.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.934 | 0.25 | 1.513 / 55 | element 1, asphere |
| 2 | infinity | 0.35 | 1.47 / 65 | stop |
| 3 | infinity | 0.05 | 1.59 / 30 | element 2 |
| 4 | 1.785 | 0.99 | air | asphere |
| 5 | 1.664 | 0.14 | 1.567 / 38 | element 3, asphere |
| 6 | infinity | 0.3 | 1.47 / 65 |  |
| 7 | infinity | 0.16 | 1.567 / 38 | element 4 |
| 8 | 1.4 | 0.2 | air | asphere |
| 9 | infinity | 0.5 | 1.5163 / 64 |  |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.28921 | 1.0354E-02 | 1.3115E+00 | -1.1154E+01 | 5.907E+01 | -1.6371E+02 | 1.8515E+02 |
| 4 | 8.4365 | -2.9409E-02 | 1.4598E+00 | -7.5399E+00 | -7.9715E+00 | 1.5651E+02 | -3.3784E+02 |
| 5 | -23.616 | 1.4685E-01 | -6.4975E-01 | 8.5785E-01 | -5.6879E-01 | 1.5928E-01 | -9.3708E-03 |
| 8 | -10.418 | 2.3581E-02 | -1.5025E-01 | 7.9662E-02 | -3.5254E-03 | -1.2075E-02 | 2.9288E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
