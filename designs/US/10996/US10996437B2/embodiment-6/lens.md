# Miniature camera lens, 5 elements, 3.45 mm, f/1.79

- lens: US10996437B2/embodiment-6
- source: US10996437B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.45
- f_number: 1.79
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.45 mm at f/1.79, with a half field
of 43.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2086 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8628 | 0.5741 | 1.546 / 56.11 | element 1, asphere |
| 2 | -19.9566 | 0.0585 | air | asphere |
| 3 | 4.5164 | 0.3 | 1.666 / 20.37 | element 2, asphere |
| 4 | 1.9787 | 0.2594 | air | asphere |
| 5 | 12.0381 | 0.4766 | 1.546 / 56.11 | element 3, asphere |
| 6 | -13.8626 | 0.414 | air | asphere |
| 7 | -6.6636 | 0.7409 | 1.536 / 55.77 | element 4, asphere |
| 8 | -0.8466 | 0.0556 | air | asphere |
| 9 | 40.4575 | 0.4162 | 1.546 / 56.11 | element 5, asphere |
| 10 | 0.8062 | 0.368 | air | asphere |
| 11 | infinity | 0.2069 | 1.517 / 64.17 |  |
| 12 | infinity | 0.6298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.6382 | 9.6667E-03 | 1.3399E-01 | -8.5878E-01 | 2.8695E+00 | -6.2784E+00 | 8.8198E+00 | -7.6908E+00 |
| 2 | -99 | -1.3662E-01 | 5.8345E-01 | -2.0169E+00 | 5.5202E+00 | -1.1732E+01 | 1.7529E+01 | -1.6908E+01 |
| 3 | 14.9231 | -1.8075E-01 | 7.1579E-01 | -1.8929E+00 | 4.1002E+00 | -6.8237E+00 | 7.9187E+00 | -5.8341E+00 |
| 4 | 0.5539 | -1.0725E-01 | 1.1699E-01 | 1.4671E+00 | -1.0733E+01 | 3.986E+01 | -8.8699E+01 | 1.1825E+02 |
| 5 | 60.9123 | -1.7062E-01 | 5.567E-01 | -4.6234E+00 | 2.3261E+01 | -7.3378E+01 | 1.4426E+02 | -1.7154E+02 |
| 6 | 13.6154 | -6.2493E-02 | -3.8409E-01 | 1.9659E+00 | -6.9365E+00 | 1.5245E+01 | -2.1217E+01 | 1.8171E+01 |
| 7 | 20.8412 | 2.5082E-02 | -1.048E-01 | 1.1202E-01 | -3.2463E-01 | 6.4798E-01 | -7.311E-01 | 4.5408E-01 |
| 8 | -4.3042 | -7.6371E-03 | -2.9718E-01 | 7.058E-01 | -9.6542E-01 | 8.2561E-01 | -4.2635E-01 | 1.2889E-01 |
| 9 | 40.6073 | -2.4703E-01 | 6.3315E-02 | 2.9144E-02 | -1.604E-02 | 1.4998E-03 | 6.5379E-04 | -2.1227E-04 |
| 10 | -6.2152 | -1.4454E-01 | 7.772E-02 | -3.0232E-02 | 7.5369E-03 | -1.163E-03 | 8.9277E-05 | -6.4083E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 3.7836E+00 | -8.0336E-01 |
| 2 | 9.3565E+00 | -2.249E+00 |
| 3 | 2.3999E+00 | -4.3491E-01 |
| 4 | -8.6871E+01 | 2.711E+01 |
| 5 | 1.1249E+02 | -3.0814E+01 |
| 6 | -8.766E+00 | 1.8382E+00 |
| 7 | -1.4385E-01 | 1.8304E-02 |
| 8 | -2.1065E-02 | 1.4416E-03 |
| 9 | 2.5171E-05 | -1.1372E-06 |
| 10 | -1.1763E-07 | -1.3264E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.45 | mm | 0.0138 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.15 | mm | 0.0252 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.55 | mm | 0.0444 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 11.88 | mm | 0.095 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.73 | mm | 0.0138 | printed | lens table of Embodiment 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.51 | mm | 0.0121 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
