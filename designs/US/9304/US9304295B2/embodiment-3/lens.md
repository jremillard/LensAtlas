# Miniature camera lens, 6 elements, 3.56 mm, f/2.5

- lens: US9304295B2/embodiment-3
- source: US9304295B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2.5
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.56 mm at f/2.5, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.868 | 0.33 | 1.5 / 66 | element 1, asphere |
| 2 | 3.132 | 0.081 | air | asphere |
| 3 | infinity | 0.014 | air | stop |
| 4 | 1.602 | 0.464 | 1.535 / 56.3 | element 2, asphere |
| 5 | 3.74 | 0.28 | air | asphere |
| 6 | 289.335 | 0.44 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.228 | 0.068 | air | asphere |
| 8 | -1.632 | 0.6 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.803 | 0.05 | air | asphere |
| 10 | 387.53 | 0.509 | 1.634 / 23.8 | element 5, asphere |
| 11 | 6.135 | 0.061 | air | asphere |
| 12 | 1.52 | 0.873 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.348 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.1881 | -5.4914E-02 | 2.0352E-01 | -3.4708E-01 | 3.4051E-01 | -1.5507E-01 | 0 | 0 |
| 2 | -9.6326 | -4.9752E-01 | 1.2283E+00 | -2.1218E+00 | 2.148E+00 | -1.0017E+00 | 0 | 0 |
| 4 | -0.51691 | -5.3087E-01 | 8.8526E-01 | -1.6405E+00 | 1.8411E+00 | -1.0962E+00 | 1.9196E-02 | 0 |
| 5 | -9.1189 | -1.5561E-01 | -1.5533E-01 | 3.6493E-01 | -6.476E-01 | 6.3842E-01 | -2.6925E-01 | 0 |
| 6 | 3 | -1.3425E-01 | -1.0507E-01 | 6.5483E-03 | 7.5723E-02 | -8.2042E-02 | 7.1683E-02 | 0 |
| 7 | -1.8642 | -1.7795E-01 | -3.7754E-02 | 1.9918E-01 | -1.4579E-01 | -2.4732E-02 | 5.5197E-02 | 0 |
| 8 | -1.1498 | -1.2013E-01 | 7.3517E-02 | 4.1595E-01 | -8.0463E-01 | 6.1833E-01 | -1.6628E-01 | 0 |
| 9 | -0.58623 | -2.0658E-01 | 2.8992E-01 | -2.4133E-01 | 1.114E-01 | -3.2045E-02 | 1.0243E-02 | 0 |
| 10 | -10 | 9.6735E-03 | -1.4732E-01 | 9.7435E-02 | -4.6946E-02 | -8.8781E-04 | 5.9432E-03 | 0 |
| 11 | -10 | 1.1619E-01 | -3.0218E-01 | 2.9549E-01 | -1.7356E-01 | 6.1076E-02 | -1.1356E-02 | 8.3927E-04 |
| 12 | -3.6876 | -1.5807E-01 | 1.8629E-02 | 2.0659E-02 | -9.7136E-03 | 2.1777E-03 | -2.681E-04 | 1.0394E-05 |
| 13 | -1.5188 | -2.0193E-01 | 1.0433E-01 | -4.3773E-02 | 1.2984E-02 | -2.4224E-03 | 2.5213E-04 | -1.1255E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -38.68 | mm | 0.309 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.86 | mm | 0.0389 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.87 | mm | 0.047 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 145.15 | mm | 1.16 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.84 | mm | 0.0787 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 29.02 | mm | 0.232 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
