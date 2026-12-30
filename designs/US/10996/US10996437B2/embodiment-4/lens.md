# Miniature camera lens, 5 elements, 3.45 mm, f/1.9

- lens: US10996437B2/embodiment-4
- source: US10996437B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 1.9
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.45 mm at f/1.9, with a half field
of 43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1919 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.847 | 0.5538 | 1.546 / 56.11 | element 1, asphere |
| 2 | -17.3737 | 0.0595 | air | asphere |
| 3 | 5.2118 | 0.3 | 1.666 / 20.37 | element 2, asphere |
| 4 | 1.9671 | 0.23 | air | asphere |
| 5 | 8.8856 | 0.4862 | 1.546 / 56.11 | element 3, asphere |
| 6 | -13.8626 | 0.4436 | air | asphere |
| 7 | -6.6872 | 0.7458 | 1.536 / 55.77 | element 4, asphere |
| 8 | -0.8501 | 0.0656 | air | asphere |
| 9 | 37.5502 | 0.4287 | 1.546 / 56.11 | element 5, asphere |
| 10 | 0.7885 | 0.3615 | air | asphere |
| 11 | infinity | 0.2069 | 1.517 / 64.17 |  |
| 12 | infinity | 0.6183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5232 | 1.8132E-02 | 1.0992E-01 | -1.0132E+00 | 4.6105E+00 | -1.3227E+01 | 2.358E+01 | -2.5438E+01 |
| 2 | -91.8526 | -1.2478E-01 | 5.3947E-01 | -1.7617E+00 | 4.1986E+00 | -7.9325E+00 | 1.0942E+01 | -1.0162E+01 |
| 3 | 14.1744 | -1.9134E-01 | 9.4801E-01 | -3.7384E+00 | 1.319E+01 | -3.5977E+01 | 6.7414E+01 | -8.013E+01 |
| 4 | 0.3983 | -1.1154E-01 | 1.4071E-02 | 2.5927E+00 | -1.6461E+01 | 5.7373E+01 | -1.2287E+02 | 1.6009E+02 |
| 5 | 71.0717 | -1.8622E-01 | 6.4698E-01 | -5.2025E+00 | 2.619E+01 | -8.3569E+01 | 1.6794E+02 | -2.0627E+02 |
| 6 | -38.0294 | -6.5142E-02 | -3.7212E-01 | 1.9241E+00 | -6.6165E+00 | 1.412E+01 | -1.9091E+01 | 1.5891E+01 |
| 7 | 19.8172 | 3.6491E-02 | -2.2661E-01 | 6.6898E-01 | -1.6639E+00 | 2.5837E+00 | -2.4506E+00 | 1.3744E+00 |
| 8 | -4.2385 | -3.1296E-02 | -1.9212E-01 | 4.7404E-01 | -6.5699E-01 | 5.7169E-01 | -2.9666E-01 | 8.8909E-02 |
| 9 | 0.243 | -2.6954E-01 | 1.2368E-01 | -4.5965E-02 | 3.9E-02 | -2.3437E-02 | 7.6714E-03 | -1.4054E-03 |
| 10 | -5.7118 | -1.6725E-01 | 1.2691E-01 | -7.7664E-02 | 3.4188E-02 | -1.0464E-02 | 2.1396E-03 | -2.774E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.5171E+01 | -3.8398E+00 |
| 2 | 5.6487E+00 | -1.4309E+00 |
| 3 | 5.4093E+01 | -1.5796E+01 |
| 4 | -1.1614E+02 | 3.5921E+01 |
| 5 | 1.4149E+02 | -4.1295E+01 |
| 6 | -7.451E+00 | 1.5194E+00 |
| 7 | -4.1738E-01 | 5.2981E-02 |
| 8 | -1.4256E-02 | 9.4986E-04 |
| 9 | 1.3744E-04 | -5.6292E-06 |
| 10 | 2.0615E-05 | -6.6835E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.92 | mm | 0.0394 | printed | lens table of Embodiment 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 9.99 | mm | 0.0799 | printed | lens table of Embodiment 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.74 | mm | 0.0139 | printed | lens table of Embodiment 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.48 | mm | 0.0118 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
