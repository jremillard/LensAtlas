# Miniature camera lens, 4 elements, 2.535 mm, f/2.8

- lens: US8704937B2/example-8
- source: US8704937B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.535
- f_number: 2.8
- half_field_deg: 44.32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Optics, Inc. from the patent "Imaging optical system,
imaging device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.535 mm at f/2.8, with a half field of 44.32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.324 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.561 | 0.421 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -4.752 | -0.005 | air | asphere |
| 3 | infinity | 0.507 | air | stop |
| 4 | -4.145 | 0.27 | 1.63469 / 23.87 | element 2, asphere |
| 5 | 2.805 | 0.05 | air | asphere |
| 6 | 8.315 | 1.082 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -0.851 | 0.05 | air | asphere |
| 8 | 1.04 | 0.4 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.549 | 1.3571 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 18.171 | -1.3883E-01 | -2.0287E-01 | 1.1037E-01 | -4.6731E-01 | 0 | 0 |
| 2 | -38.314 | -1.839E-01 | -2.5883E-01 | 6.3256E-01 | -9.4019E-01 | 0 | 0 |
| 4 | 21.624 | -6.0941E-01 | 7.1699E-01 | -6.2853E-01 | -9.2867E-01 | 1.2861E+00 | 0 |
| 5 | -90 | -3.2546E-01 | 3.5043E-01 | -2.0668E-01 | -1.6468E-01 | 1.4187E-01 | 0 |
| 6 | -36.879 | -1.3624E-01 | 3.2628E-01 | -3.6534E-01 | 2.2437E-01 | -5.2067E-02 | 0 |
| 7 | -3.2944 | -2.419E-01 | 2.5809E-01 | -2.691E-01 | 1.8941E-01 | -3.9948E-02 | 0 |
| 8 | -3.7483 | -1.453E-01 | -1.4589E-02 | 4.6366E-02 | -2.3103E-02 | 5.1407E-03 | -4.0592E-04 |
| 9 | -2.5349 | -1.6754E-01 | 8.5564E-02 | -3.194E-02 | 7.8447E-03 | -1.1504E-03 | 7.2555E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.535 | mm | 0.0101 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.324 deg | 2.434 | mm | 0.0487 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
