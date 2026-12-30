# Miniature camera lens, 5 elements, 3.76 mm, f/1.79

- lens: US11333855B2/embodiment-8
- source: US11333855B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 1.79
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.76 mm at f/1.79, with a half field
of 38.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3867 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5299 | 0.7297 | 1.546 / 56.11 | element 1, asphere |
| 2 | 6.6653 | 0.03 | air | asphere |
| 3 | 3.8473 | 0.25 | 1.666 / 20.37 | element 2, asphere |
| 4 | 2.1889 | 0.3936 | air | asphere |
| 5 | 173.897 | 0.371 | 1.546 / 56.11 | element 3, asphere |
| 6 | -20.8876 | 0.5107 | air | asphere |
| 7 | 124.6009 | 0.6397 | 1.546 / 56.11 | element 4, asphere |
| 8 | -2.0687 | 0.3444 | air | asphere |
| 9 | 1.5548 | 0.2542 | 1.536 / 55.77 | element 5, asphere |
| 10 | 0.7285 | 0.2627 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.17 | |
| 12 | infinity | 0.504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1451 | 5.2087E-03 | 2.7536E-02 | -6.7676E-04 | -2.0564E-01 | 6.3126E-01 | -8.5191E-01 | 6.0203E-01 |
| 2 | 38.5616 | -2.0011E-01 | -4.3461E-01 | 7.2270E+00 | -3.0995E+01 | 7.1669E+01 | -9.8775E+01 | 8.0970E+01 |
| 3 | -28.3207 | -1.7374E-01 | -4.6867E-01 | 7.3205E+00 | -3.0643E+01 | 6.9123E+01 | -9.2202E+01 | 7.2136E+01 |
| 4 | 2.0764 | -1.1659E-01 | 2.7381E-01 | -1.4932E+00 | 9.2327E+00 | -3.3382E+01 | 6.9408E+01 | -8.2875E+01 |
| 5 | -99.0000 | -1.4651E-01 | 2.5749E-01 | -1.8668E+00 | 7.4183E+00 | -1.8131E+01 | 2.7251E+01 | -2.4546E+01 |
| 6 | -1.1689 | -1.2692E-01 | 1.7249E-01 | -9.5316E-01 | 2.8098E+00 | -5.2269E+00 | 6.1551E+00 | -4.4483E+00 |
| 7 | -98.2325 | -1.9927E-02 | -1.0302E-02 | -1.0463E-01 | 1.8961E-01 | -1.7387E-01 | 8.1264E-02 | -1.7947E-02 |
| 8 | -0.1704 | -6.3232E-02 | 2.3005E-01 | -4.7257E-01 | 5.9530E-01 | -4.6349E-01 | 2.2369E-01 | -6.4765E-02 |
| 9 | -27.0150 | -6.7778E-01 | 6.0959E-01 | -3.4161E-01 | 1.4191E-01 | -4.3612E-02 | 9.3925E-03 | -1.3174E-03 |
| 10 | -5.8568 | -3.0931E-01 | 2.5908E-01 | -1.4301E-01 | 5.3651E-02 | -1.3755E-02 | 2.3410E-03 | -2.5104E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.1653E-01 | 3.2373E-02 |
| 2 | -3.6538E+01 | 7.0247E+00 |
| 3 | -3.0425E+01 | 5.3163E+00 |
| 4 | 5.2889E+01 | -1.3944E+01 |
| 5 | 1.2073E+01 | -2.4469E+00 |
| 6 | 1.7987E+00 | -3.0782E-01 |
| 7 | 1.3713E-03 | 3.2655E-05 |
| 8 | 1.0275E-02 | -6.8627E-04 |
| 9 | 1.0713E-04 | -3.8149E-06 |
| 10 | 1.5265E-05 | -3.9861E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | lens table of Embodiment 8 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.46 | mm | 0.0277 | printed | lens table of Embodiment 8 in text.md |
| f_element2 | focal length of element 2 in air |  | -8.11 | mm | 0.0649 | printed | lens table of Embodiment 8 in text.md |
| f_element3 | focal length of element 3 in air |  | 34.18 | mm | 0.273 | printed | lens table of Embodiment 8 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.73 | mm | 0.0298 | printed | lens table of Embodiment 8 in text.md |
| f_element5 | focal length of element 5 in air |  | -2.86 | mm | 0.0229 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
