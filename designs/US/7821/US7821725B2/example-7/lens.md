# Camera lens, 4 elements, 2.98 mm, f/3

- lens: US7821725B2/example-7
- source: US7821725B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image pickup
apparatus and mobile terminal". It has 4 elements and 4 aspheric surfaces. The focal length is 2.98
mm at f/3.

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
| 1 | 0.8972 | 0.23 | 1.509 / 57 | element 1, asphere |
| 2 | infinity | 0.32 | 1.47 / 65 | stop |
| 3 | infinity | 0.17 | 1.59 / 30 | element 2 |
| 4 | 1.7366 | 0.9 | air | asphere |
| 5 | 2.9346 | 0.16 | 1.57 / 32 | element 3, asphere |
| 6 | infinity | 0.3 | 1.47 / 65 |  |
| 7 | infinity | 0.25 | 1.571 / 35 | element 4 |
| 8 | 2.0535 | 0.2 | air | asphere |
| 9 | infinity | 0.5 | 1.5163 / 64 |  |
| 10 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.33501 | -9.9711E-02 | 1.1986E+00 | -1.3543E+01 | 7.4034E+01 | -1.9965E+02 | 2.08E+02 | 0 |
| 4 | 4.5625 | 8.7911E-02 | 8.1083E-01 | 9.2733E-01 | -3.5398E+01 | 2.0752E+02 | -3.5034E+02 | 0 |
| 5 | -30 | 1.3309E-02 | -6.172E-01 | 1.0949E+00 | -9.587E-01 | 4.2392E-01 | -9.6215E-02 | 1.4963E-02 |
| 8 | -3.5072 | -6.9375E-02 | -1.0731E-01 | 7.9785E-02 | -1.0276E-02 | -1.0272E-02 | 3.6958E-03 | -3.2844E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.23 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
