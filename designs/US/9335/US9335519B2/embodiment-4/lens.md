# Miniature camera lens, 6 elements, 3.413 mm, f/2.4

- lens: US9335519B2/embodiment-4
- source: US9335519B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.413
- f_number: 2.4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.413 mm at
f/2.4, with a half field of 35 degrees.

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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06766 | air | stop |
| 2 | 3.04878 | 0.487318 | 1.565 / 58 | element 1, asphere |
| 3 | -7.09009 | 0.709991 | air | asphere |
| 4 | -1.43163 | 0.3 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.32912 | 0.200897 | air | asphere |
| 6 | 8.38244 | 0.67283 | 1.565 / 58 | element 3, asphere |
| 7 | -2.61902 | 0.056493 | air | asphere |
| 8 | 11.54583 | 0.3 | 1.607 / 26.6 | element 4, asphere |
| 9 | 9.60829 | 0.248238 | air | asphere |
| 10 | -10.4681 | 0.493445 | 1.565 / 58 | element 5, asphere |
| 11 | -0.9722 | 0.05 | air | asphere |
| 12 | 3.17256 | 0.3 | 1.543 / 56.5 | element 6, asphere |
| 13 | 0.60603 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.250324 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.55465 | -2.04744E-02 | -5.346E-02 | 4.02998E-02 | -9.01545E-02 | 0 | 0 |
| 3 | 50 | -4.06834E-02 | -4.42694E-02 | 1.90593E-02 | -4.06761E-02 | 0 | 0 |
| 4 | -0.068329 | 1.62586E-02 | -3.97672E-02 | 7.47414E-03 | -7.98339E-03 | 0 | 0 |
| 5 | 2.812943 | -1.11566E-02 | -1.4304E-02 | -3.64371E-03 | -2.84756E-04 | 0 | 0 |
| 6 | -35.928756 | -1.27474E-02 | 2.68891E-04 | -2.21446E-04 | -5.21893E-04 | 0 | 0 |
| 7 | 0.05331 | 1.25566E-02 | 2.02323E-03 | 7.52816E-04 | 1.10139E-04 | 0 | 0 |
| 8 | 29.119805 | -8.2854E-03 | -6.60797E-04 | -1.19166E-03 | -1.5247E-04 | 0 | 0 |
| 9 | 12.574354 | -2.85222E-03 | -2.54574E-03 | 5.23081E-04 | 2.09055E-04 | -4.72916E-05 | -6.20378E-06 |
| 10 | -40.782353 | 1.67498E-02 | 2.27977E-03 | -1.11486E-04 | 1.9818E-05 | 0 | 0 |
| 11 | -9.486269 | 2.5294E-02 | 5.37769E-03 | 8.29631E-05 | -1.66151E-04 | -2.4494E-05 | -1.90298E-06 |
| 12 | -34.69517 | -6.47119E-02 | 4.31205E-03 | 1.5492E-05 | 2.69482E-04 | 5.12503E-07 | -1.55201E-05 |
| 13 | -4.526706 | -4.80206E-02 | 7.52866E-03 | -8.72562E-04 | -6.75179E-05 | 1.8416E-06 | 1.85082E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4134 | mm | 0.0137 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.183 | mm | 0.0335 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.612 | mm | 0.0289 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -100.185 | mm | 0.801 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.862 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.439 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 35 deg | 2.3901 | mm | 0.0478 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 2.60328): the printed height is that without distortion.
