# Wide-angle lens, 7 elements, 2.585 mm, f/2.8

- lens: US9442277B1/embodiment-2
- source: US9442277B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.585
- f_number: 2.8
- half_field_deg: 74.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AO Ether Optronics (Shenzhen) Limited from the patent "Wide-angle lens". It has
7 elements and 6 aspheric surfaces. The focal length is 2.585 mm at f/2.8, with a half field of
74.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 74.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.262 | 0.891 | 1.946 / 18 | element 1 |
| 2 | 4.826 | 1.292 | air |  |
| 3 | 4.508 | 0.7 | 1.689 / 55.7 | element 2, asphere |
| 4 | 2.122 | 2.547 | air | asphere |
| 5 | -58.977 | 4.591 | 1.845 / 23.6 | element 3, asphere |
| 6 | -6.502 | 2.738 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 11.599 | 1.025 | 1.804 / 46.6 | element 4 |
| 9 | -10.234 | 1.55 | air |  |
| 10 | -20.799 | 0.7 | 1.946 / 18 | element 5 |
| 11 | 3.697 | 2.273 | 1.62 / 60.3 | element 6 |
| 12 | -12.895 | 0.1 | air |  |
| 13 | 6.901 | 2.866 | 1.59 / 67.8 | element 7, asphere |
| 14 | -50.304 | 1.29 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.67153 | -1.4568E-03 | -1.7521E-04 | 3.6888E-06 | 5.7704E-08 | 1.5888E-09 | 0 | 0 |
| 4 | -0.7205 | -9.1417E-04 | -5.0037E-04 | -9.4244E-06 | -2.2029E-06 | 1.6854E-07 | 0 | 0 |
| 5 | 92.047 | -9.8243E-04 | 1.4368E-05 | -9.2388E-06 | -1.6429E-07 | 2.1511E-09 | 0 | 0 |
| 6 | -0.94196 | -1.3107E-04 | -3.7994E-05 | 1.7528E-06 | -4.9129E-08 | 1.4625E-10 | 0 | 0 |
| 13 | -2.5726 | 1.0139E-04 | -3.2644E-05 | -1.3386E-06 | 1.3595E-07 | 4.7623E-09 | 1.021E-10 | -1.8913E-12 |
| 14 | -14.44 | 1.1978E-03 | -9.7322E-05 | -5.509E-06 | 3.5471E-07 | -4.885E-11 | 4.8662E-11 | 8.4777E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5847 | mm | 0.0103 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
