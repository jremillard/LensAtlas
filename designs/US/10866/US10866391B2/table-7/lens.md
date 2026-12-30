# Wide-angle lens, 4 elements, 2.12 mm, f/1.18

- lens: US10866391B2/table-7
- source: US10866391B2
- example: Table 7, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 1.18
- half_field_deg: 54.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.12 mm at f/1.18, with a half field of
54.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.682 | 0.8516 | 1.53 / 55.8 | element 1, asphere |
| 2 | -107.1318 | 0.079 | air | asphere |
| 3 | 1.3721 | 0.7687 | 1.62 / 23.5 | element 2, asphere |
| 4 | 1.8804 | 0.5977 | air | asphere |
| 5 | infinity | 0.6209 | air | stop in the patent, stop |
| 6 | 6.3976 | 1.9829 | 1.53 / 55.8 | 5 in the patent, element 3, asphere |
| 7 | -1.8668 | 0.03 | air | 6 in the patent, asphere |
| 8 | 2.4322 | 0.8604 | 1.53 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | 3.3485 | 1.5084 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3197 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.7555 | 3.4041E-02 | -8.0765E-03 | 1.4062E-03 | -1.5606E-04 | 1.0588E-05 | -3.9081E-07 | 5.9438E-09 |
| 2 | -95.1368 | 7.3896E-02 | -2.888E-02 | 6.803E-03 | -8.6467E-04 | 3.3052E-05 | 3.3156E-06 | -2.6446E-07 |
| 3 | -1.6427 | -6.5245E-02 | 7.1411E-02 | -6.3672E-02 | 2.9487E-02 | -7.5443E-03 | 1.0446E-03 | -6.3054E-05 |
| 4 | -3.1739 | 2.3701E-02 | 2.633E-02 | 2.4014E-02 | -1.1509E-01 | 1.4037E-01 | -7.4699E-02 | 1.6435E-02 |
| 6 | -10.6272 | -1.8155E-03 | -2.291E-03 | 9.2594E-04 | -2.4352E-04 | -3.1695E-05 | 3.6825E-05 | -4.7794E-06 |
| 7 | -0.5329 | -1.0641E-02 | -4.972E-03 | 1.5785E-02 | -1.1506E-02 | 4.0812E-03 | -7.3324E-04 | 5.3484E-05 |
| 8 | -5.9114 | 2.0738E-02 | -1.3888E-02 | 8.7375E-03 | -3.1144E-03 | 5.5258E-04 | -4.8435E-05 | 1.6643E-06 |
| 9 | -10.062 | 3.2409E-02 | -3.4198E-02 | 2.1306E-02 | -7.3169E-03 | 1.3322E-03 | -1.2372E-04 | 4.6292E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.13597). The
  patent means something else, or the number was misread.
