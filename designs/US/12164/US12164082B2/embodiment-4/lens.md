# Miniature camera lens, 7 elements, 1.72 mm

- lens: US12164082B2/embodiment-4
- source: US12164082B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.72
- f_number: 2.08
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The focal length is 1.72 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2589 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.1026 | 0.28 | 1.78 / 49.6 | element 1, asphere |
| 2 | 2.0229 | 0.2604 | air | asphere |
| 3 | 3.846 | 0.5531 | 1.78 / 49.6 | element 2, asphere |
| 4 | -3.7547 | 0.04 | air | asphere |
| 5 | 2.5125 | 0.25 | 1.67 / 20.4 | element 3, asphere |
| 6 | 1.7972 | 0.05 | air | asphere |
| 7 | 2.2569 | 0.28 | 1.65 / 23.5 | element 4, asphere |
| 8 | 5.6723 | 0.04 | air | asphere |
| 9 | 3.5078 | 0.6278 | 1.55 / 56.1 | element 5, asphere |
| 10 | -1.8536 | 0.03 | air | asphere |
| 11 | -7.695 | 0.28 | 1.65 / 23.5 | element 6, asphere |
| 12 | 12.9776 | 0.03 | air | asphere |
| 13 | 0.8253 | 0.3905 | 1.54 / 55.9 | element 7, asphere |
| 14 | 0.68 | 0.4458 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40 | 5.545E-01 | -7.8082E-01 | 9.5036E-01 | -7.5516E-01 | 2.9072E-01 | 0 | 0 |
| 2 | -4.5095 | 1.1402E+00 | -8.485E-01 | 4.1031E+00 | -1.0571E+01 | 2.3958E+01 | 0 | 0 |
| 3 | 3.2234 | 1.2887E-01 | -7.2546E-01 | 0 | 0 | 0 | 0 | 0 |
| 4 | -30.3086 | -7.0752E-01 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 7.0149 | -7.2764E-01 | 4.4338E-01 | -4.1753E+00 | 1.4316E+01 | -2.1322E+01 | 1E+00 | 4.942E+01 |
| 6 | -14.2559 | -1.9291E-02 | -1.6734E+00 | 5.5518E+00 | -9.9272E+00 | 7.106E+00 | 0 | 0 |
| 7 | 2.6871 | -1.3466E-01 | -1.5042E+00 | 4.3585E+00 | 4.6098E+00 | -4.0476E+01 | 6.6429E+01 | -3.6087E+01 |
| 8 | -91.6946 | 5.3536E-03 | 3.135E-01 | -4.7922E+00 | 2.635E+01 | -6.245E+01 | 6.9754E+01 | -2.9999E+01 |
| 9 | 0 | -2.3887E-01 | 8.8636E-01 | -1.1965E+00 | 5.4994E-01 | 0 | 0 | 0 |
| 10 | -1.5902 | -1.253E-01 | 1.273E-01 | -4.9493E-02 | 0 | 0 | 0 | 0 |
| 11 | -2.1711 | 1.0835E+00 | -2.935E+00 | 2.398E+00 | 2.1444E+00 | -8.7096E+00 | 8.8219E+00 | -2.959E+00 |
| 12 | -29.4346 | 1.3422E+00 | -3.5891E+00 | 5.0408E+00 | -4.4673E+00 | 2.4563E+00 | -7.5382E-01 | 9.753E-02 |
| 13 | -0.8056 | -7.1201E-01 | -5.1761E-01 | 2.1959E+00 | -2.6136E+00 | 1.5906E+00 | -4.9968E-01 | 6.3639E-02 |
| 14 | -1.7387 | -7.5333E-01 | 8.0812E-01 | -6.3929E-01 | 3.2632E-01 | -8.994E-02 | 9.8461E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.72 | mm | 0.0181 | printed | text of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.706 mm and the patent prints 1.72. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
- The patent prints A16 of surface 5 as "4942E+01", without a decimal point. It is read as
  4.942E+01.
