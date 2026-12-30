# Miniature camera lens, 5 elements, 3.278 mm, f/2.2

- lens: US12585089B2/embodiment-2
- source: US12585089B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.278
- f_number: 2.2
- half_field_deg: 37.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.278 mm at f/2.2, with a
half field of 37.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.188 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.408 | 0.478 | 1.5444 | element 1, asphere |
| 2 | 4.301 | 0.485 | air | asphere |
| 3 | 255.128 | 0.15 | 1.677 / 19.4 | element 2, asphere |
| 4 | 3.299 | 0.081 | air | asphere |
| 5 | 12.079 | 0.48 | 1.5903 / 32.38 | element 3, asphere |
| 6 | 12.932 | 0.153 | air | asphere |
| 7 | 5.021 | 0.884 | 1.5476 / 46.55 | element 4, asphere |
| 8 | -1.098 | 0.144 | air | asphere |
| 9 | 3.434 | 0.411 | 1.5626 / 42.82 | element 5, asphere |
| 10 | 0.753 | 0.478 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.11405 | 4.5473E-03 | 1.8743E-01 | -1.7454E+00 | 1.0346E+01 | -3.8E+01 | 8.7394E+01 | -1.226E+02 |
| 2 | 5.2943 | -5.6079E-03 | 1.3325E-01 | -1.8296E+00 | 1.2634E+01 | -5.3549E+01 | 1.3801E+02 | -2.1227E+02 |
| 3 | 99 | -3.2576E-01 | 9.0471E-01 | -5.649E+00 | 1.6801E+01 | -2.8207E+01 | 1.8508E+01 | 1.5373E+01 |
| 4 | -12.132 | -3.4277E-01 | 1.8084E+00 | -7.4571E+00 | 1.9926E+01 | -3.6034E+01 | 4.4135E+01 | -3.5131E+01 |
| 5 | 69.052 | -3.6341E-01 | 1.2976E+00 | -3.5404E+00 | 7.9513E+00 | -1.5652E+01 | 2.3582E+01 | -2.2932E+01 |
| 6 | 99 | -3.5991E-01 | 1.8455E-01 | -8.1962E-01 | 3.5943E+00 | -9.1868E+00 | 1.3847E+01 | -1.2405E+01 |
| 7 | -12.399 | -6.7513E-02 | -2.4736E-01 | 2.3671E-01 | 3.315E-01 | -1.1293E+00 | 1.4868E+00 | -1.1717E+00 |
| 8 | -1.4151 | 2.0066E-01 | -3.4456E-01 | 2.3739E-01 | 2.9269E-01 | -9.0956E-01 | 1.149E+00 | -8.55E-01 |
| 9 | -99 | -3.4507E-01 | -1.0598E-01 | 6.8741E-01 | -8.7971E-01 | 6.6457E-01 | -3.307E-01 | 1.1062E-01 |
| 10 | -4.1211 | -3.2018E-01 | 3.4274E-01 | -2.7389E-01 | 1.64E-01 | -7.3164E-02 | 2.3912E-02 | -5.5885E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 9.596E+01 | -3.2235E+01 |
| 2 | 1.7818E+02 | -6.2911E+01 |
| 3 | -3.7246E+01 | 2.032E+01 |
| 4 | 1.6266E+01 | -3.2773E+00 |
| 5 | 1.243E+01 | -2.8371E+00 |
| 6 | 6.146E+00 | -1.2848E+00 |
| 7 | 6.1425E-01 | -2.2208E-01 |
| 8 | 3.9201E-01 | -1.0886E-01 |
| 9 | -2.4631E-02 | 3.5059E-03 |
| 10 | 9.0133E-04 | -9.4595E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.278 | mm | 0.0131 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As printed the lens is sharp on the axis (1 µm) but not beyond half the field. A_20 of surface 8,
  printed -1.0886E-01, would have to be about -0.097; a misprint there is likely but not proven. All
  numbers are as printed. The Abbe number of the first lens is printed 0.00, a misprint.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
