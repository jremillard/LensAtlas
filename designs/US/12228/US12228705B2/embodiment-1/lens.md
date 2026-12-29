# Wide-angle lens, 5 elements, 1.948 mm, f/1.99

- lens: US12228705B2/embodiment-1
- source: US12228705B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.948
- f_number: 1.99
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical imaging system,
image capturing apparatus and electronic apparatus". It has 5 elements and 10 aspheric surfaces. The
focal length is 1.948 mm at f/1.99, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.017 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.197 | 0.447 | 1.544 / 56.114 | element 1, asphere |
| 2 | -4.927 | 0.08 | air | asphere |
| 3 | -7.864 | 0.2 | 1.66 / 20.37 | element 2, asphere |
| 4 | 7.386 | 0.083 | air | asphere |
| 5 | 2.267 | 0.226 | 1.544 / 56.114 | element 3, asphere |
| 6 | 1.956 | 0.184 | air | asphere |
| 7 | -4.531 | 0.631 | 1.544 / 56.114 | element 4, asphere |
| 8 | -0.624 | 0.08 | air | asphere |
| 9 | 1.262 | 0.29 | 1.534 / 55.77 | element 5, asphere |
| 10 | 0.52 | 0.528 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.167 |  |
| 12 | infinity | 0.259 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.0019 | -1.0755E-01 | 9.8952E-01 | -1.613E+01 | 1.3306E+02 | -7.2235E+02 | 2.7047E+03 | -7.1488E+03 |
| 2 | 53.187 | -4.3098E-02 | -3.1054E+00 | 3.0318E+01 | -2.3501E+02 | 1.1585E+03 | -3.4629E+03 | 6.1774E+03 |
| 3 | 92.12 | 3.6573E-01 | -4.4967E+00 | 3.0443E+01 | -1.6552E+02 | 5.4609E+02 | -9.4465E+02 | 5.9705E+02 |
| 4 | -72.163 | 3.582E-01 | -2.4448E+00 | 1.479E+01 | -6.2432E+01 | 1.564E+02 | -2.2057E+02 | 1.4388E+02 |
| 5 | -17.504 | -3.8854E-01 | 1.474E+00 | -1.6931E+01 | 1.0949E+02 | -4.0712E+02 | 9.3018E+02 | -1.3018E+03 |
| 6 | -6.1018 | -7.6497E-01 | 5.2712E+00 | -3.1073E+01 | 1.1841E+02 | -3.0049E+02 | 5.0492E+02 | -5.4048E+02 |
| 7 | -96.269 | -5.3629E-01 | 2.755E+00 | -5.0066E+00 | -2.3779E+00 | 2.8393E+01 | -5.7739E+01 | 5.7536E+01 |
| 8 | -1.599 | 1.1523E-01 | 4.1741E-02 | -9.5469E-01 | 2.5774E+00 | -3.4737E+00 | 3.0819E+00 | -1.7517E+00 |
| 9 | -26.401 | 2.6785E-01 | -6.7815E-01 | 6.3326E-01 | -3.6642E-01 | 1.4436E-01 | -3.7748E-02 | 6.1356E-03 |
| 10 | -3.6601 | -2.9663E-02 | -9.2031E-02 | 8.828E-02 | -4.139E-02 | 1.1106E-02 | -1.7863E-03 | 1.7068E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.1871E+04 | -8.8572E+03 |
| 2 | -6.0871E+03 | 2.5567E+03 |
| 3 | 3.621E+02 | -4.935E+02 |
| 4 | -5.2597E+00 | -2.5598E+01 |
| 5 | 1.0232E+03 | -3.4334E+02 |
| 6 | 3.3216E+02 | -8.8176E+01 |
| 7 | -2.8872E+01 | 5.8064E+00 |
| 8 | 5.4813E-01 | -7.0079E-02 |
| 9 | -5.5437E-04 | 2.1135E-05 |
| 10 | -8.9387E-06 | 1.9757E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.948 | mm | 0.00779 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.846 | mm | 0.0228 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.685 | mm | 0.0455 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -35.239 | mm | 0.282 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.253 | mm | 0.01 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.905 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- The stop is printed 0.017 behind the first vertex; it is taken at surface 1, which is negligible.
- **Doubtful value** `f_element2` (calculated -5.74091): the patent states a reference wavelength of
  555 nm but lists d-line-type indices (1.660/20.37); the printed -5.685 is not met with them.
