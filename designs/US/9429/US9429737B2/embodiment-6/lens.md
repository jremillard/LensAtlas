# Miniature camera lens, 6 elements, 3.55 mm, f/2.4

- lens: US9429737B2/embodiment-6
- source: US9429737B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.4
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.55 mm at f/2.4, with a half field
of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.656 | 0.325 | 1.566 / 61.1 | element 1, asphere |
| 2 | 2.752 | 0.089 | air | asphere |
| 3 | infinity | -0.025 | air | stop |
| 4 | 1.514 | 0.372 | 1.535 / 56.3 | element 2, asphere |
| 5 | 3.888 | 0.208 | air | asphere |
| 6 | -12.33 | 0.411 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.572 | 0.19 | air | asphere |
| 8 | -1.001 | 0.389 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.04 | 0.05 | air | asphere |
| 10 | 1.725 | 0.276 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.976 | 0.517 | air | asphere |
| 12 | 2.141 | 0.776 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.421 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.2948 | -5.3764E-02 | 7.6989E-02 | -1.3702E-01 | 9.7621E-02 | -4.4114E-02 | 0 | 0 |
| 2 | -19.971 | -2.8956E-01 | 8.4178E-01 | -1.4866E+00 | 1.3416E+00 | -5.0718E-01 | 0 | 0 |
| 4 | -7.1166 | -2.7054E-01 | 6.1799E-01 | -1.4504E+00 | 1.3445E+00 | -6.0009E-01 | 0 | 0 |
| 5 | -1.1307 | -2.3343E-01 | -2.0297E-01 | 6.3946E-02 | -2.3253E-01 | 5.0831E-02 | 4.4139E-01 | 0 |
| 6 | 3 | -2.1361E-01 | -1.6889E-01 | -1.2225E-01 | -5.8906E-02 | -2.2991E-02 | 5.4529E-01 | 0 |
| 7 | 1.9482 | -2.1431E-01 | -9.1265E-02 | 1.4366E-01 | 7.2356E-02 | -2.6183E-01 | 1.653E-01 | 0 |
| 8 | -2.0493 | -2.2537E-01 | 1.0985E-01 | 4.9762E-01 | -6.5566E-01 | 4.6886E-01 | -1.6181E-01 | 0 |
| 9 | 1.9495 | -1.8783E-01 | 3.105E-01 | -3.5702E-02 | -9.984E-02 | 1.1468E-01 | -2.552E-02 | 0 |
| 10 | -7.8073 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -9.6384 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -3.3284 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 60.62 | mm | 0.485 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.99 | mm | 0.0479 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.5 | mm | 0.1 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
