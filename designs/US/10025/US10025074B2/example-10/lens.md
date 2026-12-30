# Miniature camera lens, 6 elements, 5.175 mm, f/2.15

- lens: US10025074B2/example-10
- source: US10025074B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.175
- f_number: 2.15
- half_field_deg: 28.03
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 5.175 mm at f/2.15, with a half field of
28.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.03 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.33 | air |  |
| 2 | infinity | -0.33 | air | stop |
| 3 | 2.0166 | 0.856 | 1.534 / 55.64 | element 1, asphere |
| 4 | 122.6989 | 0.07 | air | asphere |
| 5 | 191.0352 | 0.297 | 1.635 / 23.9 | element 2, asphere |
| 6 | 4.173 | 0.527 | air | asphere |
| 7 | 5.0012 | 0.753 | 1.534 / 55.64 | element 3, asphere |
| 8 | 6.8549 | 0.365 | air | asphere |
| 9 | -7.6274 | 0.535 | 1.534 / 55.64 | element 4, asphere |
| 10 | -6.4979 | 0.063 | air | asphere |
| 11 | 11 | 0.816 | 1.534 / 55.64 | element 5, asphere |
| 12 | -100 | 0.524 | air | asphere |
| 13 | 1.928 | 0.596 | 1.534 / 55.64 | element 6, asphere |
| 14 | 1.046 | 0.561 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.4367 | 0 | -8.31218E-03 | 0 | 4.25279E-03 | 0 | -4.76301E-03 | 0 |
| 4 | 10 | 0 | -3.39478E-02 | 0 | 6.74114E-02 | 0 | -5.84572E-02 | 0 |
| 5 | 10 | -1.08927E-02 | -1.05663E-02 | -1.19168E-01 | 4.26016E-01 | -4.72921E-01 | 2.785E-01 | -1.34109E-01 |
| 6 | -2.1351 | 9.43473E-03 | -6.32732E-02 | 9.32421E-02 | 1.73826E-02 | -2.30533E-02 | -1.14047E-02 | -1.99841E-02 |
| 7 | 0 | 2.8257E-03 | -4.57685E-02 | -2.06937E-02 | 2.34206E-02 | 7.52085E-03 | -7.66681E-03 | -4.20704E-03 |
| 8 | -12.9731 | -3.17101E-02 | -3.59803E-02 | 4.73245E-03 | -8.24162E-03 | -1.2325E-02 | 1.05482E-02 | 7.95228E-03 |
| 9 | 0 | 7.67593E-03 | -6.58527E-02 | -5.52321E-02 | 1.16295E-01 | 1.63364E-02 | -1.42187E-01 | 1.11034E-01 |
| 10 | 10 | 9.13419E-02 | -2.07093E-01 | 1.35584E-01 | -1.88624E-02 | -2.58317E-03 | 1.4339E-03 | -1.26162E-03 |
| 11 | 0.2461 | 2.00349E-02 | -3.47403E-02 | -9.51093E-03 | -1.80772E-04 | 1.05088E-03 | 4.60889E-04 | -8.03238E-05 |
| 12 | 0 | -2.77716E-02 | 1.67979E-05 | -6.20993E-03 | -2.54983E-03 | -6.29161E-04 | 1.16366E-06 | 1.49694E-04 |
| 13 | -12 | 0 | -1.32191E-01 | 0 | 2.92668E-02 | 0 | -2.98105E-03 | 0 |
| 14 | -3.5343 | -1.1399E-01 | 2.99548E-02 | -7.9932E-03 | 2.2916E-04 | 3.04995E-03 | -9.37427E-04 | 5.485E-05 |

| surface | A10 | A11 | A12 | A14 | A16 |
|---|---|---|---|---|---|
| 3 | -1.13076E-03 | 0 | 3.15131E-04 | 1.49756E-03 | -8.61222E-04 |
| 4 | 1.15331E-02 | 0 | 8.96741E-03 | -6.71059E-03 | 1.43163E-03 |
| 5 | 4.10709E-02 | 0 | 0 | 0 | 0 |
| 6 | 2.22481E-02 | 0 | 0 | 0 | 0 |
| 7 | 2.22569E-05 | 0 | 0 | 0 | 0 |
| 8 | -5.75629E-03 | 0 | 0 | 0 | 0 |
| 9 | -2.78507E-02 | 0 | 0 | 0 | 0 |
| 10 | 9.79663E-06 | 0 | 0 | 0 | 0 |
| 11 | -3.11872E-04 | 0 | 0 | 0 | 0 |
| 12 | 1.51793E-04 | 0 | 0 | 0 | 0 |
| 13 | -1.75756E-04 | 0 | 4.87059E-05 | 3.79474E-07 | 0 |
| 14 | -4.66081E-05 | -5.45639E-06 | 5.91255E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.175 | mm | 0.0207 | printed | lens table of Example 10 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.731 | mm | 0.0538 | printed | lens table of Example 10 in text.md |
| f_element6 | focal length of element 6 in air |  | -5.597 | mm | 0.0448 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
