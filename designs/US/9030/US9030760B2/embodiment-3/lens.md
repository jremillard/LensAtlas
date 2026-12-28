# Miniature camera lens, 4 elements, 1.65 mm, f/2.15

- lens: US9030760B2/embodiment-3
- source: US9030760B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.65
- f_number: 2.15
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.65 mm at f/2.15, with a half field of
36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.995 | 0.309 | 1.542 / 62.9 | element 1, asphere |
| 2 | 4.928 | 0.007 | air | asphere |
| 3 | infinity | 0.17 | air | stop |
| 4 | 32 | 0.219 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.932 | 0.123 | air | asphere |
| 6 | 73.463 | 0.484 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.298 | 0.031 | air | asphere |
| 8 | -2.345 | 0.2 | 1.535 / 55.7 | element 4, asphere |
| 9 | 0.371 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.3732 | -6.2222E-02 | -1.4826E-01 | -2.2748E+01 | 2.1886E+02 | -9.4419E+02 | 1.3137E+03 | 0 |
| 2 | 44.239 | -6.8262E-01 | -5.8744E+00 | 1.5494E+02 | -2.1403E+03 | 1.2652E+04 | -2.7264E+04 | 0 |
| 4 | -90 | -2.016E+00 | 5.8083E+00 | -1.0796E+02 | 5.8387E+02 | -1.0145E+03 | 0 | 0 |
| 5 | 3.0991 | -1.5502E+00 | 7.022E+00 | -5.1092E+01 | 1.502E+02 | -1.6013E+02 | 0 | 0 |
| 6 | 90 | -1.035E+00 | 1.9075E+01 | -1.5154E+02 | 8.012E+02 | -2.6702E+03 | 4.9602E+03 | -3.9405E+03 |
| 7 | -4.5638 | -3.1737E+00 | 3.3212E+01 | -2.1775E+02 | 8.7601E+02 | -1.8863E+03 | 2.007E+03 | -8.3375E+02 |
| 8 | -90 | 1.1137E+00 | -1.0882E+01 | 3.9393E+01 | -8.0183E+01 | 9.9149E+01 | -6.7868E+01 | 1.8964E+01 |
| 9 | -7.0432 | -3.1834E-01 | -3.6954E-01 | 1.4151E+00 | -1.5206E+00 | -2.8499E-03 | 9.5608E-01 | -4.3035E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.65 | mm | 0.0066 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.17 | mm | 0.0254 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.56 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.58 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
