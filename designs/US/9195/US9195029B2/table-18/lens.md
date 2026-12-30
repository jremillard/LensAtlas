# Miniature camera lens, 6 elements, 4.44 mm

- lens: US9195029B2/table-18
- source: US9195029B2
- example: Table 18, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical system". It
has 6 elements and 11 aspheric surfaces. The focal length is 4.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop |
| 2 | 2.9776 | 0.653 | 1.547 / 56.1 | element 1, asphere |
| 3 | -6.7918 | 0.155 | air | asphere |
| 4 | -9.4028 | 0.398 | 1.547 / 56.1 | element 2, asphere |
| 5 | -2.7372 | 0.1 | air | asphere |
| 6 | -2.6918 | 0.448 | 1.62 / 25.6 | element 3, asphere |
| 7 | -107.9531 | 0.539 | air | asphere |
| 8 | -1.782 | 0.726 | 1.547 / 56.1 | element 4, asphere |
| 9 | -1.6362 | 0.1 | air | asphere |
| 10 | 4.7577 | 0.54 | 1.547 / 56.1 | element 5, asphere |
| 11 | 3.0549 | 0.218 | air | conic |
| 12 | 1.7245 | 0.772 | 1.547 / 56.1 | element 6, asphere |
| 13 | 1.4507 | 0.405 | air | asphere |
| 14 | infinity | 0.3 | 1.519 / 64.2 |  |
| 15 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.6E-02 | -6E-03 | -4.1E-02 | 3.6E-02 | -2.6E-02 | 1E-03 |
| 3 | 22.034 | -3.3E-02 | -1.8E-02 | -2.9E-02 | 2.4E-02 | -9E-03 | 0 |
| 4 | 47.548 | -1.8E-02 | -5E-03 | -2.6E-02 | 2.6E-02 | -3E-03 | 0 |
| 5 | -1.413 | -2E-02 | 7E-03 | -1.6E-02 | 1.9E-02 | -6E-03 | 0 |
| 6 | 0 | 2.7E-02 | -1.8E-02 | 1.3E-02 | 7E-03 | -3E-03 | -1E-03 |
| 7 | 0 | 3.5E-02 | -2.1E-02 | 1.1E-02 | -2E-03 | 1E-03 | 0 |
| 8 | -3.97 | -8.4E-02 | 6E-02 | -2E-02 | 9E-03 | -2E-03 | 0 |
| 9 | -0.554 | -2.4E-02 | 4.3E-02 | -1.5E-02 | 7E-03 | -1E-03 | 0 |
| 10 | -0.601 | -4E-03 | -2E-03 | 0 | 0 | 0 | 0 |
| 11 | -8.349 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | -4.304 | -7.3E-02 | 2.6E-02 | -6E-03 | 1E-03 | 0 | 0 |
| 13 | -3.661 | -5.3E-02 | 1.5E-02 | -3E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43963 | mm | 0.0178 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.87953 | mm | 0.031 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.91968 | mm | 0.0554 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.4607 | mm | 0.0357 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.2566 | mm | 0.106 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.591 | mm | 0.141 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4547.3 | mm | 36.4 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.45486 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: back focus, focal
  lengths of the elements, focal length, conic constants, distance to the image, aspheric terms.
- K is taken as the usual conic constant (the aspheric formula is not in the text). The coefficients
  are printed to only 3 decimals.
- **Doubtful value** `f_element6` (calculated -5507.77): printed -4547.3, the table gives -5508; a
  nearly powerless element whose focal length is lost in the rounding of the radii and indices.
- Index: the patent does not say for which light it is. 2 of the 3 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
