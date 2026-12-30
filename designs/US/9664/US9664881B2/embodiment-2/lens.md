# Miniature camera lens, 6 elements, 4.8 mm, f/2

- lens: US9664881B2/embodiment-2
- source: US9664881B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by HOYA CORPORATION from the patent "Imaging optical system". It has 6
elements and 12 aspheric surfaces. The focal length is 4.8 mm at f/2, with a half field of 37.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.783 | 0.84 | 1.4971 / 81.6 | element 1, asphere |
| 2 | 10.242 | 0 | air | asphere |
| 3 | infinity | 0.11 | air | stop in the patent, stop |
| 4 | 2.817 | 0.25 | 2.00178 / 19.3 | 3 in the patent, element 2, asphere |
| 5 | 2.285 | 0.66 | air | 4 in the patent, asphere |
| 6 | -57.342 | 0.41 | 1.54358 / 55.7 | 5 in the patent, element 3, asphere |
| 7 | 12.072 | 0.15 | air | 6 in the patent, asphere |
| 8 | 5.424 | 0.36 | 1.54358 / 55.7 | 7 in the patent, element 4, asphere |
| 9 | -109.05 | 0.36 | air | 8 in the patent, asphere |
| 10 | -279.68 | 0.53 | 1.60641 / 23.9 | 9 in the patent, element 5, asphere |
| 11 | 253.92 | 0.12 | air | 10 in the patent, asphere |
| 12 | 2.693 | 0.64 | 1.54358 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.353 | 0.43 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.35 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.64 | 6.68646E-03 | 1.41491E-03 | -6.63094E-03 | 4.04931E-03 | -2.12962E-03 | 0 |
| 2 | 0 | -7.24173E-02 | 7.90472E-02 | -7.24825E-02 | 3.39585E-02 | -7.35998E-03 | 0 |
| 4 | -1.2 | -4.20543E-02 | 6.37923E-02 | -2.9313E-02 | 1.07067E-02 | -1.58091E-04 | 0 |
| 5 | 2.55 | -3.70221E-02 | 1.57799E-02 | 3.00567E-02 | -3.8832E-02 | 1.69941E-02 | 0 |
| 6 | 0 | -5.635E-02 | -4.53111E-03 | 1.7055E-02 | -1.3823E-02 | 5.20595E-03 | 0 |
| 7 | 0 | -8.87993E-02 | -1.90934E-02 | -1.71206E-04 | 7.70437E-03 | -1.20274E-03 | 0 |
| 8 | 0 | -1.7032E-02 | -4.70317E-02 | -9.86428E-03 | 9.75E-03 | -1.28911E-03 | 0 |
| 9 | 0 | 1.40209E-02 | -4.73063E-02 | 8.94713E-03 | 2.465E-03 | -6.1E-04 | 0 |
| 10 | 0 | 5.17961E-02 | -1.44315E-01 | 8.15019E-02 | -2.40731E-02 | 3.96456E-03 | -2.82333E-04 |
| 11 | 0 | 1.32072E-02 | -6.57207E-02 | 2.93835E-02 | -6.22187E-03 | 6.78766E-04 | -3.02496E-05 |
| 12 | -45.2 | -1.53977E-01 | 4.46199E-02 | -5.96722E-03 | 4.26724E-04 | -1.51912E-05 | 1.8008E-07 |
| 13 | -10.1 | -5.52598E-02 | 1.27355E-02 | -1.66877E-03 | 7.90401E-05 | 1.54248E-06 | -1.78769E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
