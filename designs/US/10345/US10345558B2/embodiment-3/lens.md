# Miniature camera lens, 6 elements, 4.126 mm, f/2.2

- lens: US10345558B2/embodiment-3
- source: US10345558B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.126
- f_number: 2.2
- half_field_deg: 34.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.126 mm at f/2.2, with a
half field of 34.95 degrees.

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
- Half field: 34.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.281 | air | stop |
| 2 | 1.815 | 0.555 | 1.535 / 55.7 | element 1, asphere |
| 3 | -18.25 | 0.047 | air | asphere |
| 4 | 2.438 | 0.25 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.278 | 0.291 | air | asphere |
| 6 | 30.562 | 0.392 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.784 | 0.216 | air | asphere |
| 8 | -1.847 | 0.25 | 1.535 / 55.7 | element 4, asphere |
| 9 | -4.958 | 0.23 | air | asphere |
| 10 | -1.751 | 0.302 | 1.636 / 23.9 | element 5, asphere |
| 11 | -1.815 | 0.1 | air | asphere |
| 12 | 2.109 | 1 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.363 | 0.293 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.034 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0856 | 1.0485E-02 | 2.5578E-02 | -3.3826E-02 | -1.0989E-02 | 9.1784E-02 | -5.9123E-02 | 0 |
| 3 | 0 | -2.4744E-03 | 1.5863E-01 | -1.5692E-01 | 2.4844E-02 | 4.9796E-02 | -4.9869E-02 | 0 |
| 4 | -30.092 | -5.9958E-02 | 8.1906E-02 | 4.8353E-02 | -1.7208E-01 | 4.4833E-02 | -6.4308E-03 | 0 |
| 5 | -6.0042 | -2.9221E-02 | 9.9743E-04 | 1.595E-01 | -2.979E-01 | 1.7282E-01 | -3.6741E-02 | 0 |
| 6 | 0 | -2.8395E-02 | -5.4868E-02 | 3.0889E-03 | 6.4614E-02 | -2.7678E-03 | -1.1158E-02 | 0 |
| 7 | -15.47 | -2.6262E-02 | -6.7003E-02 | 2.1464E-02 | 1.0147E-02 | 3.1533E-02 | 8.394E-03 | 0 |
| 8 | 0 | -3.2003E-02 | -9.0086E-02 | 9.3739E-02 | -2.6288E-02 | 3.565E-02 | 6.3949E-02 | -4.9096E-02 |
| 9 | 15.608 | -1.7398E-01 | 1.9295E-02 | 3.8081E-02 | 3.3249E-02 | -1.0291E-02 | 4.224E-04 | 1.0648E-03 |
| 10 | -12.208 | -6.1915E-02 | -4.0918E-02 | 1.0231E-01 | -4.4218E-02 | 9.2237E-04 | 4.736E-03 | -2.6944E-03 |
| 11 | -0.38223 | 8.0596E-02 | -4.132E-02 | 2.9049E-02 | 9.1629E-03 | -4.815E-03 | -3.7156E-03 | 1.3101E-03 |
| 12 | -2.426 | -1.7894E-01 | 9.127E-02 | -6.5557E-02 | 3.8609E-02 | -1.2213E-02 | 1.9056E-03 | -1.1688E-04 |
| 13 | -1.4931 | -9.8572E-02 | 3.14E-02 | -1.3426E-02 | 4.4456E-03 | -9.1056E-04 | 1.016E-04 | -4.6674E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1263 | mm | 0.0165 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 8 to 13 were missing or had been read wrongly.
