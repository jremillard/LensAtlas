# Camera lens, 4 elements, 2.9 mm, f/2.88

- lens: US7821725B2/example-1
- source: US7821725B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image pickup
apparatus and mobile terminal". It has 4 elements and 4 aspheric surfaces. The focal length is 2.9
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
| 1 | 0.932 | 0.25 | 1.513 / 55 | element 1, asphere |
| 2 | infinity | 0.3 | 1.47 / 65 | stop |
| 3 | infinity | 0.11 | 1.572 / 35 | element 2 |
| 4 | 1.813 | 0.95 | air | asphere |
| 5 | 2.19 | 0.19 | 1.572 / 35 | element 3, asphere |
| 6 | infinity | 0.3 | 1.47 / 65 |  |
| 7 | infinity | 0.23 | 1.572 / 35 | element 4 |
| 8 | 1.732 | 0.2 | air | asphere |
| 9 | infinity | 0.5 | 1.5163 / 64 |  |
| 10 | infinity | 0.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.096957 | 4.1805E-02 | -8.9339E-02 | 5.2932E-01 | 0 | 0 | 0 | 0 |
| 4 | 8.553 | 1.3231E-01 | -1.1205E+00 | 7.7847E+00 | -1.6966E+01 | 0 | 0 | 0 |
| 5 | -43.973 | 1.4086E-01 | -6.5644E-01 | 8.5453E-01 | -5.742E-01 | 1.5055E-01 | 1.0404E-03 | -8.2412E-04 |
| 8 | -13.068 | 2.8672E-02 | -1.4556E-01 | 6.8155E-02 | -4.1885E-03 | -9.3538E-03 | 2.6924E-03 | -1.094E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.23 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `bf` (calculated 0.217557): printed fB 0.23; the paraxial focus of the printed
  data is 0.218.
