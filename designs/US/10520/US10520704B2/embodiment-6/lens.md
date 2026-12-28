# Camera lens, 6 elements, 5.77 mm, f/1.25

- lens: US10520704B2/embodiment-6
- source: US10520704B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.77
- f_number: 1.25
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image capturing
apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length is
5.77 mm at f/1.25, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.5 | 3 | 1.923 / 18.9 | element 1 |
| 2 | 3.564 | 2.319 | air |  |
| 3 | -2.605 | 0.996 | 1.65 / 21.5 | element 2, asphere |
| 4 | -5.373 | 0.1 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 15.545 | 2.097 | 1.799 / 42.3 | element 3 |
| 7 | -7.766 | 1.612 | air |  |
| 8 | 5.728 | 2.5 | 1.544 / 56 | element 4, asphere |
| 9 | 42.01 | 0.116 | air | asphere |
| 10 | 13.421 | 1.991 | 1.544 / 56 | element 5, asphere |
| 11 | -2.732 | 0.269 | air | asphere |
| 12 | -1.549 | 0.6 | 1.65 / 21.5 | element 6, asphere |
| 13 | -3.043 | 2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.79876 | 5.7085E-03 | 1.7303E-05 | 0 | 0 |
| 4 | -4.281 | 2.3616E-03 | 1.5254E-04 | 0 | 0 |
| 8 | -7.4324 | 2.843E-03 | -2.2979E-04 | 7.0554E-06 | 0 |
| 9 | 93.18 | -8.4612E-03 | 4.8216E-04 | -9.6586E-06 | 0 |
| 10 | -77.506 | 2.3667E-04 | -3.416E-04 | 5.6119E-05 | -2.203E-06 |
| 11 | -7.7416 | -1.2E-03 | 3.1352E-04 | -4.0596E-05 | 1.7614E-06 |
| 12 | -4.4372 | 4.7239E-03 | -2.4633E-04 | -2.2108E-05 | 1.9907E-06 |
| 13 | -13.793 | 1.0801E-02 | -4.5033E-04 | 2.8705E-06 | 9.235E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.77 | mm | 0.0231 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.77 | mm | 0.134 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.06 | mm | 0.0725 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.75 | mm | 0.054 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.9 | mm | 0.0952 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.36 | mm | 0.0349 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.77 | mm | 0.0462 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
