# Infrared lens, 6 elements, 5.54 mm, f/1.85

- lens: US10895716B2/embodiment-2
- source: US10895716B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 1.85
- half_field_deg: 39.2
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 12 aspheric surfaces. The focal length is 5.54 mm at f/1.85, with a half field of 39.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.655 | air | stop |
| 2 | 1.952 | 0.923 | 1.536 / 56.1 | element 1, asphere |
| 3 | 7.269 | 0.157 | air | asphere |
| 4 | 9.064 | 0.31 | 1.641 / 19.4 | element 2, asphere |
| 5 | 4.227 | 0.28 | air | asphere |
| 6 | infinity | 0.131 | air |  |
| 7 | 14.216 | 0.405 | 1.564 / 30.2 | element 3, asphere |
| 8 | 11.043 | 0.328 | air | asphere |
| 9 | 7.381 | 0.371 | 1.641 / 19.4 | element 4, asphere |
| 10 | 8.45 | 0.477 | air | asphere |
| 11 | 24.401 | 0.7 | 1.567 / 28.2 | element 5, asphere |
| 12 | -2.107 | 0.285 | air | asphere |
| 13 | -4.945 | 0.521 | 1.564 / 30.2 | element 6, asphere |
| 14 | 2.165 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.508 / 64.2 |  |
| 16 | infinity | 0.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.14694 | 1.069E-03 | 4.3558E-05 | 3.1689E-03 | -4.3904E-03 | 2.368E-03 | -5.4343E-04 | 0 |
| 3 | 14.726 | -4.1586E-02 | 2.1823E-02 | -1.1234E-02 | 3.0877E-03 | -5.785E-04 | 0 | 0 |
| 4 | 34.234 | -6.8438E-02 | 6.7716E-02 | -3.4531E-02 | 1.3328E-02 | -3.6437E-03 | 6.9508E-04 | 0 |
| 5 | 9.7054 | -5.1603E-02 | 5.7618E-02 | -2.4785E-02 | 4.8037E-03 | 2.2115E-04 | 0 | 0 |
| 7 | -99 | -7.1005E-02 | 2.9962E-02 | -4.0141E-02 | 2.4132E-02 | -9.662E-03 | 8.4014E-04 | 0 |
| 8 | 42.068 | -8.8899E-02 | 3.5176E-02 | -2.3224E-02 | -4.8859E-03 | 1.3039E-02 | -7.4504E-03 | 1.4739E-03 |
| 9 | 6.7381 | -1.1302E-01 | 5.784E-02 | -4.5972E-02 | 3.1491E-02 | -1.3851E-02 | 3.1521E-03 | -2.8874E-04 |
| 10 | 0.3147 | -1.0113E-01 | 3.4159E-02 | -1.9996E-02 | 1.1927E-02 | -3.4881E-03 | 4.6072E-04 | -2.1983E-05 |
| 11 | 46.468 | -1.9551E-03 | -1.9592E-02 | 2.0016E-03 | 1.0489E-03 | -3.9281E-04 | 1.045E-04 | -2.04E-05 |
| 12 | -5.6513 | 1.8822E-02 | -2.3219E-02 | 9.9597E-03 | -2.2361E-03 | 3.2393E-04 | -3.4194E-05 | 2.2632E-06 |
| 13 | -3.1039 | -1.0295E-01 | 3.7757E-02 | -4.2427E-03 | -3.4199E-04 | 1.5815E-04 | -2.0637E-05 | 1.4036E-06 |
| 14 | -13.053 | -6.8742E-02 | 2.8169E-02 | -7.9684E-03 | 1.4996E-03 | -1.8937E-04 | 1.5615E-05 | -7.913E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 2.1342E-06 | -8.7482E-08 |
| 12 | -3.9861E-08 | -2.487E-09 |
| 13 | -5.0465E-08 | 7.5996E-10 |
| 14 | 2.2081E-08 | -2.5781E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.69 | mm | 0.0375 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.67 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -91.9 | mm | 0.735 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 80.18 | mm | 0.641 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.45 | mm | 0.0276 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
