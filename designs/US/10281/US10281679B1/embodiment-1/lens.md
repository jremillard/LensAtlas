# Miniature camera lens, 7 elements, 3.852 mm, f/2.18

- lens: US10281679B1/embodiment-1
- source: US10281679B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.852
- f_number: 2.18
- half_field_deg: 37.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.852 mm at f/2.18, with a half field of
37.53 degrees.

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
- Half field: 37.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.025 | air | stop in the patent, stop |
| 2 | 4.757 | 0.22 | 1.6613 / 20.37 | 1 in the patent, element 1, asphere |
| 3 | 3.888 | 0.025 | air | 2 in the patent, asphere |
| 4 | 2.172 | 0.479 | 1.713 / 53.94 | 3 in the patent, element 2, asphere |
| 5 | 13.372 | 0.327 | air | 4 in the patent, asphere |
| 6 | 11.603 | 0.21 | 1.6397 / 23.53 | 5 in the patent, element 3, asphere |
| 7 | 5.502 | 0.294 | air | 6 in the patent, asphere |
| 8 | -3.293 | 0.367 | 1.6397 / 23.53 | 7 in the patent, element 4, asphere |
| 9 | -4.009 | 0.253 | air | 8 in the patent, asphere |
| 10 | -2.861 | 0.826 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.069 | 0.03 | air | 10 in the patent, asphere |
| 12 | 6.288 | 0.458 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.283 | 0.05 | air | 12 in the patent, asphere |
| 14 | 2.38 | 0.32 | 1.6713 / 19.24 | 13 in the patent, element 7, asphere |
| 15 | 1.103 | 0.847 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.41447 | -1.956E-02 | -2.4133E-02 | -3.626E-03 | -6.6197E-02 | 5.4407E-02 | 9.0225E-03 | -1.7829E-02 |
| 3 | 0.085807 | 5.3082E-02 | -9.3452E-02 | -1.6579E-02 | -4.281E-02 | -4.1328E-02 | 1.2528E-01 | -5.2902E-02 |
| 4 | 1.3797 | 4.8483E-02 | -5.4931E-02 | 7.841E-02 | -5.6328E-02 | -6.0749E-02 | 1.3867E-01 | -6.3454E-02 |
| 5 | 1.6256 | -5.1778E-02 | 7.3611E-02 | -4.9222E-02 | 1.9924E-01 | -3.5847E-02 | -1.9832E-01 | 1.3405E-01 |
| 6 | 0 | -9.4034E-02 | -5.2001E-02 | 8.7918E-02 | -1.4182E-03 | 7.3493E-05 | 0 | 0 |
| 7 | 0 | -7.2004E-03 | 1.462E-03 | -4.6197E-04 | -2.3263E-03 | -5.9389E-05 | 0 | 0 |
| 8 | 1.2231 | -2.4155E-02 | 4.9049E-02 | 1.3661E-02 | -2.0828E-02 | -2.0673E-03 | 4.092E-03 | 3.7114E-04 |
| 9 | -0.0029922 | -5.922E-02 | 4.4279E-02 | -8.492E-03 | 9.0704E-03 | 1.7856E-03 | -7.5912E-05 | -6.3036E-05 |
| 10 | -0.53747 | 1.4141E-02 | 2.3472E-02 | 1.7228E-03 | -1.7209E-03 | -4.842E-04 | 1.5776E-04 | -2.5541E-06 |
| 11 | -3.608 | -4.7799E-02 | 4.0967E-02 | -5.3377E-03 | -3.8409E-04 | 1.6664E-05 | 4.7605E-06 | 2.3371E-07 |
| 12 | 0 | -1.069E-02 | -8.0071E-05 | -1.4473E-04 | -4.3511E-05 | -9.3843E-06 | 2.0513E-06 | 7.0192E-08 |
| 13 | 0.53186 | -1.3012E-02 | -3.3211E-03 | 2.4158E-04 | -7.2732E-05 | 1.9821E-06 | 5.9996E-07 | -4.768E-09 |
| 14 | -4.5457 | -3.2534E-02 | 4.4204E-03 | -3.0649E-04 | 4.7218E-06 | 2.9863E-06 | -1.3366E-07 | -2.144E-08 |
| 15 | -5.0821 | -2.687E-02 | 3.4318E-03 | 3.1037E-05 | -1.753E-05 | -1.0016E-06 | -1.8116E-08 | 1.0837E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.852 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -35.504 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.453 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -35.833 | mm | 0.287 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.739 | mm | 0.0219 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -27.179 | mm | 0.217 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.378 | mm | 0.027 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.53 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `f_element1` (calculated -35.7909): printed value is about 1% short of the
  value from the table's d-line index (high-dispersion element, probably another wavelength).
