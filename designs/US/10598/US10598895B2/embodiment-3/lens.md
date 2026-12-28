# Miniature camera lens, 7 elements, 3.775 mm, f/2.2

- lens: US10598895B2/embodiment-3
- source: US10598895B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.775
- f_number: 2.2
- half_field_deg: 38.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.775 mm at f/2.2, with a half field of
38.45 degrees.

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
- Half field: 38.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop in the patent, stop |
| 2 | 38.1419 | 0.2 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 15.1871 | 0.134 | air | 2 in the patent, asphere |
| 4 | 2.5908 | 0.583 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -8.0072 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.6923 | 0.205 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.1049 | 0.528 | air | 6 in the patent, asphere |
| 8 | 9.5659 | 0.43 | 1.7174 / 29.5 | 7 in the patent, element 4, asphere |
| 9 | 3.9168 | 0.235 | air | 8 in the patent, asphere |
| 10 | -9.791 | 1.125 | 1.5388 / 56.07 | 9 in the patent, element 5, asphere |
| 11 | -0.7502 | 0.02 | air | 10 in the patent, asphere |
| 12 | 21.9492 | 0.2 | 1.9108 / 35.25 | 11 in the patent, element 6, asphere |
| 13 | 3.7315 | 0.359 | air | 12 in the patent, asphere |
| 14 | 3.3295 | 0.2 | 1.5388 / 56.07 | 13 in the patent, element 7, asphere |
| 15 | 0.7925 | 0.554 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.1253E-02 | 7.7855E-02 | -4.7093E-02 | 1.4643E-02 | -6.3589E-02 | 1.1726E-01 | -6.2022E-02 |
| 3 | -98.944 | -1.0215E-01 | 1.5491E-01 | -2.8679E-02 | -1.7908E-01 | 1.5021E-01 | 6.8117E-02 | -9.3395E-02 |
| 4 | -14.593 | 1.65E-02 | 7.9314E-03 | 1.2959E-02 | -7.1078E-02 | -8.0253E-02 | 2.2772E-01 | -1.4719E-01 |
| 5 | -19.162 | -7.2519E-02 | -4.6469E-02 | 1.3217E-01 | -1.7635E-01 | 1.1839E-02 | 1.093E-01 | -6.4342E-02 |
| 6 | 0 | -6.6379E-02 | -4.9243E-02 | 9.575E-02 | -7.8488E-02 | -2.4114E-02 | 6.5963E-02 | -2.3383E-02 |
| 7 | 0 | -6.3268E-02 | -4.614E-02 | 5.1146E-02 | -2.1205E-02 | -3.6638E-02 | 4.109E-02 | -1.0725E-02 |
| 8 | -96.314 | -1.1831E-01 | -5.2826E-03 | -1.6035E-02 | 2.7108E-02 | 1.5875E-02 | -2.8566E-02 | 9.6492E-03 |
| 9 | 5.5397 | -1.0275E-01 | 4.0931E-03 | 3.3646E-03 | 8.0271E-04 | 1.7293E-03 | -1.0312E-03 | 7.1692E-05 |
| 10 | 31.569 | -9.8972E-04 | 2.181E-02 | -8.9232E-03 | -6.2937E-05 | 9.7557E-04 | 4.5617E-05 | -1.3446E-04 |
| 11 | -3.3377 | -7.9303E-02 | 3.1816E-02 | -8.0968E-04 | -4.6435E-04 | -1.2561E-04 | -3.5168E-05 | 1.3112E-06 |
| 12 | 84.096 | -1.7858E-02 | -2.6762E-05 | -2.8319E-04 | -2.9196E-04 | 1.4064E-05 | 9.166E-06 | 9.5049E-07 |
| 13 | -55.273 | -1.3455E-02 | -2.088E-03 | -1.5508E-04 | 2.2644E-05 | 6.3126E-06 | 1.2424E-06 | 2.2424E-07 |
| 14 | -24.401 | -4.3946E-02 | 2.578E-03 | 3.3133E-04 | 2.3123E-05 | 6.0922E-07 | -1.3463E-07 | -7.7852E-08 |
| 15 | -5.1088 | -3.8678E-02 | 5.7887E-03 | -4.1195E-04 | -8.8782E-06 | 5.6263E-07 | 2.4421E-07 | -7.8938E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.775 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -37.376 | mm | 0.299 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.654 | mm | 0.0292 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.574 | mm | 0.133 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.493 | mm | 0.0759 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.937 | mm | 0.0395 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.979 | mm | 0.0158 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.445 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -37.7233), `f_element3` (calculated -16.7146): the
  patent's table of focal lengths is about 1% off the value from the element's own radii, thickness
  and index.
