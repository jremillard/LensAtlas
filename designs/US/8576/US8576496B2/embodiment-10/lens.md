# Miniature camera lens, 2 elements, 2.67 mm, f/2.69

- lens: US8576496B2/embodiment-10
- source: US8576496B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.67
- f_number: 2.69
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 2.67 mm at f/2.69, with a half field of 31.9
degrees.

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
- Half field: 31.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.061 | air | stop |
| 2 | 1.231 | 1.061 | 1.535 / 56.3 | element 1, asphere |
| 3 | infinity | 0.378 | air | asphere |
| 4 | -39.063 | 0.978 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.544 | 0.4 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.62393 | -2.9501E-01 | 3.1912E+00 | -1.6802E+01 | 4.0863E+01 | -3.706E+01 | 0 |
| 3 | 0 | -3.5669E-01 | 4.6615E-01 | -2.4507E+00 | 2.6116E+00 | -8.729E-01 | 0 |
| 4 | -1 | -4.0997E-01 | -2.6855E+00 | 1.5318E+01 | -5.5963E+01 | 1.0047E+02 | -9.8837E+01 |
| 5 | -1 | -1.745E-01 | 7.0184E-02 | -1.1194E-01 | 1.1916E-01 | -7.1522E-02 | 1.6803E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.67 | mm | 0.0107 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.3 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.03 | mm | 0.0402 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
