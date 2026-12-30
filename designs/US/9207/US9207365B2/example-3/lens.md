# Miniature camera lens, 4 elements, 4.89 mm, f/2.2

- lens: US9207365B2/example-3
- source: US9207365B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 2.2
- half_field_deg: 30.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kabushiki Kaisha Toshiba from the patent "Imaging lens and solid state
imaging device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.89 mm at f/2.2,
with a half field of 30.4 degrees.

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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.15005 | 0.95372 | 1.52305 / 65.93 | element 1, asphere |
| 2 | 44.43164 | 0.16829 | air | asphere |
| 3 | 5.81997 | 0.47848 | 1.63193 / 23.33 | element 2, asphere |
| 4 | 3.33123 | 0.84775 | air | asphere |
| 5 | -5.52235 | 0.85386 | 1.54414 / 55.99 | element 3, asphere |
| 6 | -1.7809 | 0.18307 | air | asphere |
| 7 | 29.64786 | 0.8683 | 1.53438 / 56.2 | element 4, asphere |
| 8 | 1.76169 | 0.9261 | air | asphere |
| 9 | infinity | 0.15 | 1.45844 / 67.83 |  |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.10559837 | 1.790709E-02 | -1.092953E-02 | 1.79489E-03 | -2.49962E-03 | -4.7405E-04 | -3.0073E-04 |
| 2 | -2500.419876 | -6.338023E-02 | -1.795624E-02 | 1.539966E-02 | -4.04648E-03 | -5.5268E-04 | 0 |
| 3 | 2.80849001 | -6.895896E-02 | 1.016882E-02 | -3.499867E-02 | 5.620004E-02 | -2.629145E-02 | 4.13838E-03 |
| 4 | -0.38744864 | 2.211225E-03 | 5.88465E-03 | -9.32198E-03 | 5.94414E-03 | 7.27966E-03 | -3.40137E-03 |
| 5 | 11.97621036 | 5.769052E-02 | -1.962753E-02 | 1.430996E-02 | -5.7053E-03 | 3.2445E-04 | 2.1721E-04 |
| 6 | -6.03303296 | -1.901123E-02 | 1.957884E-02 | 1.78096E-03 | -1.39782E-03 | -2.293E-05 | 2.969E-05 |
| 7 | 152.03688902 | -7.28568E-02 | 8.86396E-03 | 4.22735E-03 | -1.55662E-03 | 1.9118E-04 | -7.35E-06 |
| 8 | -6.5576775 | -4.916767E-02 | 1.335533E-02 | -3.26096E-03 | 4.1292E-04 | -2.112E-05 | -5.2321E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints ω = 30.4. It is the half angle: the full field of 61 degrees is usual for
  a telephone camera.
