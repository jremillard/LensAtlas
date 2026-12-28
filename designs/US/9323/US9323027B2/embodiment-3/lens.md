# Wide-angle lens, 5 elements, 1.553 mm, f/2.6

- lens: US9323027B2/embodiment-3
- source: US9323027B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.553
- f_number: 2.6
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KOLEN CO., LTD from the patent "Optical lens system". It has 5 elements and 8
aspheric surfaces. The focal length is 1.553 mm at f/2.6, with a half field of 98 degrees.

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
- Half field: 98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.9285 | 0.6 | 1.713 / 53.94 | element 1 |
| 2 | 2.5774 | 2.3248 | air |  |
| 3 | -4.6463 | 2.0612 | 1.636 / 23.89 | element 2, asphere |
| 4 | -2.9341 | 0.414 | air | asphere |
| 5 | infinity | 0.2553 | air | stop in the patent, stop |
| 6 | -3.0128 | 1.8973 | 1.532 / 55.86 | element 3, asphere |
| 7 | -2.6153 | 0.1 | air | asphere |
| 8 | 2.612 | 1.8884 | 1.532 / 55.86 | element 4, asphere |
| 9 | -1.7033 | 0.0977 | air | asphere |
| 10 | -1.5162 | 0.3735 | 1.636 / 23.89 | element 5, asphere |
| 11 | -6.2664 | 1 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.2 |  |
| 13 | infinity | 0.6058 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.6E-03 | 2E-04 | -1E-04 | 0 |
| 4 | 0 | 2.43E-02 | -4E-03 | 7E-04 | 0 |
| 6 | 9.9406 | 4.74E-02 | 9.51E-02 | -2.324E-01 | 2.69E-01 |
| 7 | 0.5068 | -5.3E-03 | -8.2E-03 | 2.1E-03 | -7E-04 |
| 8 | -1.3891 | -1.7E-03 | 3E-04 | -8E-04 | -6E-04 |
| 9 | -0.1709 | 1.24E-02 | 2.5E-03 | 1.2E-03 | 3E-04 |
| 10 | -0.3153 | 1.16E-02 | 9.6E-03 | 2.1E-03 | 6E-04 |
| 11 | 0 | 1.86E-02 | 2.5E-03 | 1.1E-03 | -2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5528 | mm | 0.00621 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
