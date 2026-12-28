# Miniature camera lens, 5 elements, 4.36 mm, f/2.58

- lens: US8379324B2/table-25
- source: US8379324B2
- example: Table 25, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: 2.58
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.36 mm at f/2.58, with a half field of
33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.245 | air | stop |
| 2 | 1.53714 | 0.541 | 1.544 / 55.9 | element 1, asphere |
| 3 | -93.3216 | 0.083 | air | asphere |
| 4 | 8.4756 | 0.258 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.39231 | 0.483 | air | asphere |
| 6 | -4.6017 | 0.732 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.2061 | 0.43 | air | asphere |
| 8 | -16.6034 | 0.788 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.17323 | 0.249 | air | asphere |
| 10 | -1.00821 | 0.335 | 1.544 / 55.9 | element 5, asphere |
| 11 | 9.3458 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.470073 | 2.75624E-02 | 1.97564E-02 | -8.31019E-03 | 3.60011E-02 | -3.08206E-02 | 1.47229E-02 | 0 |
| 3 | 100 | 3.74869E-02 | -1.64857E-02 | 3.42619E-02 | -4.74857E-02 | 1.79904E-02 | -1.63474E-02 | 0 |
| 4 | -5 | -2.60359E-03 | 8.22007E-03 | -2.11831E-02 | 6.05183E-02 | -1.13257E-01 | 1.5618E-02 | 0 |
| 5 | -1.94574 | 1.47472E-02 | 4.64604E-02 | 2.04546E-02 | 3.73003E-03 | 1.75175E-02 | 1.20738E-03 | 0 |
| 6 | 0.461178 | -1.05959E-01 | 4.0934E-02 | -1.30248E-01 | 8.65006E-02 | 1.24392E-02 | 3.12046E-02 | 0 |
| 7 | -1.69932 | -1.55872E-01 | 5.25804E-02 | -7.12227E-02 | 6.02928E-02 | -3.65624E-02 | 1.3123E-02 | 0 |
| 8 | 73.0718 | -1.94245E-01 | 2.90886E-02 | 3.61147E-03 | -8.71349E-03 | 1.1758E-02 | -5.19556E-03 | 0 |
| 9 | -0.787674 | 6.59688E-02 | -1.80552E-02 | 3.26318E-02 | -1.23E-02 | 1.06168E-03 | 1.01428E-04 | 0 |
| 10 | -1.65264 | 1.19636E-01 | -4.26393E-02 | 7.60087E-03 | -6.31923E-04 | 5.83293E-05 | -4.21234E-06 | -1.10947E-07 |
| 11 | -1 | -1.09722E-02 | -1.04576E-02 | 2.23618E-03 | -6.93179E-05 | -3.40002E-05 | -1.97031E-06 | 9.46402E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.4 | mm | 0.131 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00025 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.65 | mm | 0.0132 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
