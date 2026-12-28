# Miniature camera lens, 6 elements, 3.78 mm, f/1.9

- lens: US9671588B2/embodiment-1
- source: US9671588B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 1.9
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.78 mm at f/1.9, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.247 | air | stop |
| 2 | 1.755 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.662 | 0.151 | air | asphere |
| 4 | 2.133 | 0.594 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.662 | 0.069 | air | asphere |
| 6 | -38.635 | 0.265 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.83 | 0.293 | air | asphere |
| 8 | 3.671 | 0.31 | 1.633 / 23.4 | element 4, asphere |
| 9 | 3.527 | 0.33 | air | asphere |
| 10 | -12.309 | 0.899 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.035 | 0.05 | air | asphere |
| 12 | 2.468 | 0.451 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.75 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.58403 | -4.1244E-02 | 8.8742E-03 | 6.8214E-03 | -1.5515E-02 | 0 | 0 |
| 3 | -1.7275 | -8.7529E-02 | 4.0028E-02 | -3.618E-02 | 0 | 0 | 0 |
| 4 | -7.683 | 1.2639E-02 | -5.2013E-02 | -1.4139E-02 | 9.2136E-03 | 0 | 0 |
| 5 | -90 | -2.1623E-03 | -1.9764E-01 | 1.7852E-01 | -5.454E-02 | 0 | 0 |
| 6 | 89.992 | 1.3639E-01 | -4.2352E-01 | 4.5265E-01 | -2.1953E-01 | 4.0773E-02 | 0 |
| 7 | 3.1605 | 3.8318E-03 | -1.1664E-01 | 1.0855E-01 | -5.8999E-02 | 1.1469E-02 | 0 |
| 8 | -59.209 | -2.1805E-02 | -3.237E-02 | 4.3459E-03 | 1.3091E-02 | -5.2554E-03 | 0 |
| 9 | -18.336 | -7.9011E-02 | 3.1538E-02 | -2.1342E-02 | -1.449E-02 | 2.1447E-02 | -5.3783E-03 |
| 10 | -3.347 | 7.7778E-02 | -1.2567E-01 | 1.3643E-01 | -9.6542E-02 | 3.6315E-02 | -5.4872E-03 |
| 11 | -5.5845 | -5.0173E-02 | 1.4292E-02 | 9.6967E-03 | -9.4547E-04 | -1.0958E-03 | 1.8051E-04 |
| 12 | -0.24679 | -2.1999E-01 | 6.7649E-02 | -1.0551E-02 | 9.7036E-04 | -7.6596E-05 | 4.1836E-06 |
| 13 | -4.3394 | -9.0041E-02 | 3.2227E-02 | -8.5109E-03 | 1.3883E-03 | -1.3093E-04 | 5.5499E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 419.65 | mm | 3.36 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.12 | mm | 0.033 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -843.52 | mm | 6.75 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.18 | mm | 0.0174 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -858.178): nearly powerless element, too sensitive to
  rounded radii (-843.52 printed, -858 from table).
