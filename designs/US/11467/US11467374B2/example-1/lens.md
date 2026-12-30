# Wide-angle lens, 7 elements, 1.216 mm, f/2

- lens: US11467374B2/example-1
- source: US11467374B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.216
- f_number: 2
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Fixed
focal length lens system and camera". It has 7 elements and 8 aspheric surfaces. The focal length is
1.216 mm at f/2, with a half field of 53.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.8944 | 0.9 | 1.8042 / 46.5 | element 1 |
| 2 | 4.9232 | 1.6104 | air |  |
| 3 | 2.4616 | 0.8 | 1.53345 / 55.6 | element 2, asphere |
| 4 | 0.9605 | 2.842 | air | asphere |
| 5 | -3.0092 | 1.4 | 1.65521 / 21.1 | element 3, asphere |
| 6 | -2.4688 | 0.5557 | air | asphere |
| 7 | infinity | 0.3623 | air | stop |
| 8 | 6.6507 | 1.8 | 1.618 / 63.4 | element 4 |
| 9 | -3.1427 | 0.2 | air |  |
| 10 | -28.4478 | 0.7 | 1.65521 / 21.1 | element 5, asphere |
| 11 | 1.998 | 0.005 | 1.56732 / 42.8 | element 6, asphere |
| 12 | 1.998 | 2.66 | 1.53345 / 55.6 | element 7, asphere |
| 13 | -3.1843 | 1.3396 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -2.77345 | -8.69299E-03 | 6.40902E-04 | -1.84432E-05 | 2.66558E-07 | 0 | 0 |
| 4 | -1.37298 | 7.00751E-03 | 2.15555E-02 | -1.66384E-02 | 6.07196E-03 | -1.14461E-03 | 9.08834E-05 |
| 5 | -0.673669 | -2.29936E-02 | -3.25541E-03 | 2.82193E-03 | -2.02837E-04 | -1.34352E-05 | 3.55056E-23 |
| 6 | -1.93923 | -1.50364E-02 | 1.54529E-03 | 6.56925E-04 | -1.14482E-04 | 2.89897E-06 | 3.55056E-23 |
| 10 | 154.327 | 1.19846E-02 | -1.81563E-02 | 5.98018E-03 | -7.03437E-04 | -1.53803E-05 | 3.55056E-23 |
| 11 | -0.568372 | 1.23446E-01 | -8.1268E-02 | 2.27669E-02 | -2.63734E-03 | 5.60579E-05 | 3.55056E-23 |
| 12 | -0.568372 | 1.23446E-01 | -8.1268E-02 | 2.27669E-02 | -2.63734E-03 | 5.60579E-05 | 3.55056E-23 |
| 13 | -13.7037 | -2.89921E-02 | 7.38479E-03 | -1.02766E-03 | 6.56013E-05 | 1.3139E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2161 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A14 of surface 3: the file had the value of surface 4. The patent prints 0.
