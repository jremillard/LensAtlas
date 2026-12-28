# Miniature camera lens, 5 elements, 3.306 mm, f/1.6

- lens: US9933599B2/embodiment-2
- source: US9933599B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.306
- f_number: 1.6
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.306 mm at
f/1.6, with a half field of 41 degrees.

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
- Half field: 41.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.049078 | air | stop |
| 2 | 1.75065 | 0.487124 | 1.565 / 58 | element 1, asphere |
| 3 | 4.73413 | 0.416938 | air | asphere |
| 4 | 3.23392 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.16694 | 0.12231 | air | asphere |
| 6 | 3.48026 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | 14.95253 | 0.181416 | air | asphere |
| 8 | -1.65373 | 0.771613 | 1.565 / 58 | element 4, asphere |
| 9 | -0.86691 | 0.05 | air | asphere |
| 10 | 2.51087 | 0.483314 | 1.607 / 26.6 | element 5, asphere |
| 11 | 0.8898 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.737285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.419218 | -6.62704E-03 | 1.05603E-02 | -4.8259E-02 | 2.26043E-02 | 3.79786E-03 | -2.63531E-02 |
| 3 | 3.175133 | -5.55893E-02 | -2.40347E-02 | -1.68115E-02 | -3.88571E-02 | 2.70865E-02 | -7.64281E-03 |
| 4 | -38.827258 | -1.00127E-01 | -3.6612E-02 | -1.56711E-01 | 4.08553E-02 | 1.19529E-01 | -3.49726E-02 |
| 5 | -19.320767 | -3.41429E-02 | -4.58655E-02 | -2.35104E-02 | -1.26842E-02 | 3.15654E-02 | -3.02012E-02 |
| 6 | -36.453671 | -6.90489E-02 | -1.37913E-02 | -3.41411E-02 | 8.4594E-03 | 7.60279E-03 | -2.8394E-02 |
| 7 | 50 | -6.50822E-02 | -4.85973E-04 | 3.48079E-03 | -7.09541E-03 | 6.07597E-04 | 9.11591E-03 |
| 8 | -8.041872 | -7.12174E-03 | 8.5095E-02 | 1.80904E-02 | -5.64146E-02 | 1.3245E-02 | 2.54256E-03 |
| 9 | -3.717962 | -8.86808E-02 | 2.9104E-02 | 1.38074E-02 | -1.56903E-03 | -3.37648E-03 | 1.56183E-04 |
| 10 | 1.228396 | -2.2434E-01 | 5.29603E-02 | -1.87357E-02 | -1.03519E-02 | 1.191E-02 | -3.75988E-03 |
| 11 | -6.290971 | -8.6291E-02 | 1.62831E-02 | -2.94562E-03 | 1.13385E-04 | 2.73196E-05 | -1.21416E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.30552 | mm | 0.0132 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.62784 | mm | 0.037 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.8236 | mm | 0.0866 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.87312 | mm | 0.055 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.37294 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.54283 | mm | 0.0203 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  Abbe numbers.
- **Doubtful value** `f_element3` (calculated 6.93093): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
