# Wide-angle lens, 5 elements, 1.529 mm, f/2.8

- lens: US9323027B2/embodiment-4
- source: US9323027B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.529
- f_number: 2.8
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KOLEN CO., LTD from the patent "Optical lens system". It has 5 elements and 8
aspheric surfaces. The focal length is 1.529 mm at f/2.8, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.0899 | 0.6 | 1.713 / 53.94 | element 1 |
| 2 | 2.4305 | 2.1685 | air |  |
| 3 | -4.5965 | 2.2057 | 1.636 / 23.89 | element 2, asphere |
| 4 | -2.9415 | 0.3934 | air | asphere |
| 5 | infinity | 0.2347 | air | stop in the patent, stop |
| 6 | -2.9046 | 1.9551 | 1.532 / 55.86 | element 3, asphere |
| 7 | -2.5795 | 0.1 | air | asphere |
| 8 | 2.5648 | 1.7976 | 1.532 / 55.86 | element 4, asphere |
| 9 | -1.685 | 0.0953 | air | asphere |
| 10 | -1.5036 | 0.3548 | 1.636 / 23.89 | element 5, asphere |
| 11 | -7.1204 | 1 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.2 |  |
| 13 | infinity | 0.7121 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.8E-03 | 2E-04 | -1E-04 | 0 |
| 4 | 0 | 2.43E-02 | -3.9E-03 | 7E-04 | 0 |
| 6 | 9.5223 | 4.99E-02 | 1.07E-01 | -2.902E-01 | 3.552E-01 |
| 7 | 0.4865 | -5.2E-03 | -8E-03 | 2.4E-03 | -5E-04 |
| 8 | -1.2582 | -9E-04 | 7E-04 | -8E-04 | -7E-04 |
| 9 | -0.1697 | 1.26E-02 | 2.7E-03 | 1.2E-03 | 3E-04 |
| 10 | -0.3253 | 1.13E-02 | 9.7E-03 | 2.2E-03 | 6E-04 |
| 11 | 0 | 1.87E-02 | 3.1E-03 | 1.2E-03 | -2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5291 | mm | 0.00612 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
