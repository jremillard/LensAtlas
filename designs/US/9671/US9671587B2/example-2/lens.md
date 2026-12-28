# Miniature camera lens, 4 elements, 4.12 mm, f/1.9

- lens: US9671587B2/example-2
- source: US9671587B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 1.9
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of five optical
elements". It has 4 elements and 10 aspheric surfaces. The focal length is 4.12 mm at f/1.9, with a
half field of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.387 | air | stop |
| 2 | 1.611 | 0.763 | 1.544 / 55.57 | element 1, asphere |
| 3 | -10.607 | 0.029 | air | asphere |
| 4 | -90 | 0.19 | 1.635 / 23.91 | element 2, asphere |
| 5 | 2.765 | 0.436 | air | asphere |
| 6 | infinity | 0.611 | 1.535 / 56.16 | asphere |
| 7 | infinity | 0.461 | air | asphere |
| 8 | -15.593 | 0.499 | 1.544 / 55.57 | element 3, asphere |
| 9 | -1.287 | 0.33 | air | asphere |
| 10 | -4.102 | 0.397 | 1.535 / 56.16 | element 4, asphere |
| 11 | 1.583 | 0.23 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.697 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.2568 | 3.935E-04 | -7.359E-03 | -8.083E-03 | -4.672E-03 | 1.951E-02 | -1.568E-02 |
| 3 | 0 | -7.719E-02 | 3.516E-01 | -6.794E-01 | 8.398E-01 | -6.098E-01 | 1.774E-01 |
| 4 | 0 | -1.91E-01 | 6.296E-01 | -9.878E-01 | 1.121E+00 | -7.857E-01 | 2.355E-01 |
| 5 | -4.688 | -1.032E-01 | 3.274E-01 | -3.343E-01 | 2.949E-01 | -1.589E-01 | 5.025E-02 |
| 6 | 0 | -1.478E-01 | 1.017E-02 | -4.083E-02 | 7.088E-02 | -2.733E-02 | 0 |
| 7 | 0 | -1.083E-01 | -3.465E-03 | -1.153E-02 | 1.421E-02 | 0 | 0 |
| 8 | 0 | 1.64E-02 | -6.561E-03 | -2.031E-02 | 7.328E-03 | -1.084E-03 | 0 |
| 9 | -4.616 | -1.674E-03 | 4.337E-02 | -3.028E-02 | 6.221E-03 | -3.462E-04 | 0 |
| 10 | 0 | -5.63E-02 | 9.14E-03 | 2.745E-03 | -6.31E-04 | 3.133E-05 | 0 |
| 11 | -10.45 | -7.074E-02 | 2.387E-02 | -6.641E-03 | 1.006E-03 | -7.712E-05 | 2.355E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.2 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.11 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful value** `bf` (calculated 1.06348): the table gives 1.065 in air (matching TLA 4.78),
  printed 1.11.
