# Camera lens, 4 elements, 2.98 mm, f/2.88

- lens: US7821725B2/example-3
- source: US7821725B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image pickup
apparatus and mobile terminal". It has 4 elements and 4 aspheric surfaces. The focal length is 2.98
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
| 1 | 0.919 | 0.27 | 1.54 / 41 | element 1, asphere |
| 2 | infinity | 0.32 | 1.47 / 65 | stop |
| 3 | infinity | 0.05 | 1.58 / 29 | element 2 |
| 4 | 1.549 | 0.84 | air | asphere |
| 5 | 3.274 | 0.08 | 1.58 / 29 | element 3, asphere |
| 6 | infinity | 0.37 | 1.47 / 65 |  |
| 7 | infinity | 0.29 | 1.58 / 29 | element 4 |
| 8 | 2.952 | 0.2 | air | asphere |
| 9 | infinity | 0.5 | 1.5163 / 64 |  |
| 10 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.32759 | -7.2183E-02 | 1.5957E+00 | -1.5717E+01 | 7.4514E+01 | -1.8079E+02 | 1.8174E+02 |
| 4 | 5.3153 | 3.1496E-02 | 7.4374E-01 | 1.9502E-01 | -3.4868E+01 | 1.9812E+02 | -3.3836E+02 |
| 5 | -30 | -3.7043E-02 | -4.8338E-01 | 9.9285E-01 | -9.8344E-01 | 4.0932E-01 | -3.8158E-02 |
| 8 | -1.6307 | -6.0525E-02 | -1.2847E-01 | 8.9333E-02 | -1.0019E-02 | -1.278E-02 | 3.604E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.36 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `bf` (calculated 0.371257): printed fB 0.36; the paraxial focus of the printed
  data is 0.371.
