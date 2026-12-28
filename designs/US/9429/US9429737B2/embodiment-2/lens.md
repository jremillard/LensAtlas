# Miniature camera lens, 6 elements, 3.63 mm, f/2.4

- lens: US9429737B2/embodiment-2
- source: US9429737B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.63 mm at f/2.4, with a half field
of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.218 | 0.35 | 1.544 / 55.9 | element 1, asphere |
| 2 | -45.872 | 0.001 | air | asphere |
| 3 | infinity | 0.039 | air | stop |
| 4 | 3.094 | 0.338 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.811 | 0.224 | air | asphere |
| 6 | 40.24 | 0.401 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.558 | 0.249 | air | asphere |
| 8 | -0.889 | 0.315 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.516 | 0.03 | air | asphere |
| 10 | 1.241 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 4.34 | 0.433 | air | asphere |
| 12 | 2.789 | 0.972 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.694 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.9048 | -2.717E-02 | 8.1015E-03 | -5.0604E-02 | 8.1431E-02 | -4.7155E-02 | 0 | 0 |
| 2 | 3 | -2.1356E-01 | 6.7931E-01 | -1.3264E+00 | 1.4246E+00 | -6.6174E-01 | 0 | 0 |
| 4 | -16.948 | -2.3502E-01 | 6.7148E-01 | -1.42E+00 | 1.4345E+00 | -7.6572E-01 | 0 | 0 |
| 5 | -9.4924 | -2.4678E-01 | -6.2486E-02 | -1.254E-02 | -2.3331E-01 | 3.8733E-01 | -1.6718E-01 | 0 |
| 6 | -20 | -1.6031E-01 | -1.6835E-01 | -7.5469E-02 | 2.2431E-01 | -1.9756E-01 | 1.9635E-01 | 0 |
| 7 | -9.4568 | -1.4791E-01 | -1.8961E-01 | 6.1565E-02 | 1.5856E-01 | -2.0985E-01 | 1.2466E-01 | 0 |
| 8 | -4.5453 | -3.8419E-01 | 4.5647E-02 | 5.6141E-01 | -6.4731E-01 | 4.7526E-01 | -1.6091E-01 | 0 |
| 9 | 2.1732 | -3.0509E-01 | 2.9703E-01 | 9.9835E-03 | -9.9276E-02 | 9.3339E-02 | -2.5774E-02 | 0 |
| 10 | -9.3751 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -20 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.9719 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.54 | mm | 0.0443 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.91 | mm | 0.207 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.13 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.32 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.69 | mm | 0.0935 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
