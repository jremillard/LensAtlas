# Camera lens, 5 elements, 2.97 mm, f/1.62

- lens: US8395853B2/table-1
- source: US8395853B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.97
- f_number: 1.62
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co. from the patent "Image pick-up optical system". It has 5
elements and 6 aspheric surfaces. The focal length is 2.97 mm at f/1.62, with a half field of 37.8
degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.191227 | 1 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.022624 | 3.059 | air | asphere |
| 3 | infinity | 0.079 | air | stop |
| 4 | 50 | 1.453 | 1.53 / 55.8 | element 2, asphere |
| 5 | -4.020389 | 0.07 | air | asphere |
| 6 | 4.1 | 2.91 | 1.729 / 54.7 | element 3 |
| 7 | -4.1 | 0.01 | air |  |
| 8 | -4.096 | 0.4 | 1.847 / 23.8 | element 4 |
| 9 | 6.206 | 0.1 | air |  |
| 10 | 2.851068 | 1.923 | 1.53 / 55.8 | element 5, asphere |
| 11 | 100 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 0.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.66629 | 1.84367E-02 | -3.23783E-03 | 1.64538E-04 | -7.07044E-06 | 0 |
| 2 | -2.14994 | 1.73918E-01 | -6.0181E-02 | 2.44082E-02 | -4.62617E-03 | 1.00001E-04 |
| 4 | 0 | 5.89333E-03 | 6.48984E-04 | 4.43808E-04 | -1.07624E-04 | 0 |
| 5 | -7.18296 | -1.33251E-02 | 1.53938E-03 | 1.35143E-04 | -1.01274E-06 | 0 |
| 10 | -6.70657 | 2.36343E-02 | -5.2059E-03 | 6.16796E-04 | -6.83968E-05 | 0 |
| 11 | -1 | 2.48644E-02 | 4.4227E-03 | -1.52526E-03 | 1.02329E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.97 | mm | 0.0119 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.14 | mm | 0.0411 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.09 | mm | 0.0567 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
