# Zoom lens, 15 elements, 1 mm, f/1.86

- lens: US8804243B2/embodiment-2
- source: US8804243B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 15
elements and 12 aspheric surfaces. The focal length is 1 mm at f/1.86.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.1326 | 0.302 | 2.001 / 29.1 | element 1 |
| 2 | 15.6357 | 0.625 | air |  |
| 3 | 11.2793 | 1.199 | 1.497 / 81.6 | element 2 |
| 4 | -10.8387 | 0.309 | 1.90366 / 31.3 | element 3 |
| 5 | 33.5544 | 0.853 | 1.72916 / 54.7 | element 4 |
| 6 | -9.7737 | 0.05 | air |  |
| 7 | 7.1221 | 0.903 | 1.85135 / 40.1 | element 5 |
| 8 | -30.716 | 0.235 | air | asphere |
| 9 | -33.5544 | 0.218 | 1.88202 / 37.2 | element 6, asphere |
| 10 | 2.1367 | 0.51811 | air | asphere |
| 11 | -2.469 | 0.151 | 1.883 / 40.8 | element 7 |
| 12 | 3.1687 | 0.529 | 1.94595 / 18 | element 8 |
| 13 | -8.2975 | 5.654 | air |  |
| 14 | infinity | 0.52 | air | stop |
| 15 | 3.7919 | 0.814 | 1.88202 / 37.2 | element 9, asphere |
| 16 | -7.7437 | 0.17717 | air | asphere |
| 17 | 4.6539 | 0.76 | 1.48749 / 70.4 | element 10 |
| 18 | -4.368 | 0.151 | 2.0006 / 25.5 | element 11 |
| 19 | 3.7534 | 1.704 | air |  |
| 20 | 3.0015 | 0.697 | 1.55332 / 71.7 | element 12, asphere |
| 21 | -4.3077 | 0.719 | air | asphere |
| 22 | -3.0864 | 0.235 | 1.88202 / 37.2 | element 13, asphere |
| 23 | 2.7088 | 0.47024 | air | asphere |
| 24 | 2.1139 | 1.579 | 1.55332 / 71.7 | element 14, asphere |
| 25 | -2.1499 | 0.32726 | air | asphere |
| 26 | -16.7772 | 0.649 | 1.68893 / 31.2 | element 15 |
| 27 | -4.2346 | 0.31928 | air | asphere |
| 28 | infinity | 0.567 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 6.20808E-04 | -9.08694E-06 | -5.73246E-08 | 1.71902E-08 |
| 9 | 0 | -8.51912E-03 | 1.5974E-02 | -4.84542E-03 | 0 |
| 10 | 0 | -1.92596E-02 | 2.07121E-02 | 8.46565E-03 | -6.48639E-03 |
| 15 | 0 | -3.5168E-03 | 6.43804E-04 | 0 | 0 |
| 16 | 0 | -6.14335E-04 | 1.15427E-03 | -7.87652E-05 | -3.70779E-06 |
| 20 | 0 | -6.20378E-03 | 2.31708E-03 | 0 | 0 |
| 21 | 0 | 1.09055E-02 | -2.39663E-03 | 2.76459E-03 | -7.05716E-04 |
| 22 | 0 | 6.82382E-03 | 1.56736E-02 | 0 | 0 |
| 23 | 0 | -3.75023E-02 | 3.01747E-02 | -1.08127E-02 | 4.78843E-03 |
| 24 | 0 | -2.3677E-02 | 2.85354E-03 | -1.02162E-03 | 4.95336E-05 |
| 25 | 0 | 4.9059E-02 | -3.71387E-03 | 4.03228E-04 | 1.77149E-04 |
| 27 | 0 | 5.26944E-02 | -2.10062E-02 | 1.70493E-02 | -6.17171E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 13, 19, 21 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
