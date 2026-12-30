# Wide-angle lens, 6 elements, 2.36 mm, f/2.1

- lens: US11442248B2/example-7
- source: US11442248B2
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.36
- f_number: 2.1
- half_field_deg: 60
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 2.36 mm at f/2.1, with a half field of 60
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.327 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.408 | 0.299 | 1.5371 / 59.7 | element 1, asphere |
| 2 | 0.725 | 0.654 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 9.059 | 0.61 | 1.5371 / 59.7 | element 2, asphere |
| 5 | -1.335 | 0.028 | air | asphere |
| 6 | 2.04 | 0.663 | 1.5371 / 59.7 | element 3, asphere |
| 7 | -1.931 | 0.038 | air | asphere |
| 8 | -1.282 | 0.249 | 1.6689 / 21.9 | element 4, asphere |
| 9 | -4.101 | 0.744 | air | asphere |
| 10 | 2.682 | 0.25 | 1.5371 / 59.7 | element 5, asphere |
| 11 | 1.668 | 0.116 | air | asphere |
| 12 | -5.355 | 0.345 | 1.6689 / 21.9 | element 6, asphere |
| 13 | -100.249 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.5187 / 64 |  |
| 15 | infinity | 0.414 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.308E-01 | -4.626E-02 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | -1.268E-01 | 4.746E-02 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | -8.456E-03 | 1.187E-01 | -3.366E-01 | 3.879E-01 | 0 | 0 | 0 |
| 5 | 0 | -2.579E-02 | 6.158E-03 | -3.372E-01 | 2.95E-01 | 0 | 0 | 0 |
| 6 | 0 | 3.409E-02 | 5.121E-03 | 1.884E-02 | -5.584E-02 | 0 | 0 | 0 |
| 7 | 0 | -3.42E-02 | 4.94E-01 | -4.674E-01 | 1.493E-01 | 0 | 0 | 0 |
| 8 | 0 | 6.914E-01 | -8.402E-01 | 6.402E-01 | -1.493E-01 | 0 | 0 | 0 |
| 9 | 0 | 7.434E-01 | -9.196E-01 | 5.477E-01 | 4.575E-02 | -2.037E-01 | 7.586E-02 | -7.733E-03 |
| 10 | 0 | -4.619E-01 | 3.243E-01 | -7.935E-02 | 1.707E-02 | -8.58E-02 | 6.566E-02 | -1.514E-02 |
| 11 | 0 | -3.811E-01 | 2.528E-01 | -1.274E-01 | 4.498E-02 | -1.447E-02 | 1.94E-03 | 4.905E-05 |
| 12 | 0 | 3.455E-01 | -3.654E-01 | 1.768E-01 | -2.492E-02 | -1.415E-02 | 6.081E-03 | -6.664E-04 |
| 13 | 0 | 1.459E-01 | -1.224E-01 | 3.579E-02 | -2.005E-03 | -1.361E-03 | 2.959E-04 | -1.786E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.36 | mm | 0.00944 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
