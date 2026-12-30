# Miniature camera lens, 6 elements, 4.337 mm, f/1.9

- lens: US11054610B2/embodiment-1
- source: US11054610B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.337
- f_number: 1.9
- half_field_deg: 38.995
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.337 mm at f/1.9, with a half field of
38.995 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.297 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.995 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2 | 0.434 | 1.7101 / 38 | element 1, asphere |
| 2 | 3.391 | 0.058 | air | asphere |
| 3 | 5.069 | 0.516 | 1.5284 / 55.9 | element 2, asphere |
| 4 | 45.421 | 0.034 | air | asphere |
| 5 | 6.209 | 0.247 | 1.6471 / 23.5 | element 3, asphere |
| 6 | 2.632 | 0.235 | air | asphere |
| 7 | 9.74 | 0.414 | 1.526 / 55.8 | element 4, asphere |
| 8 | -9.918 | 0.377 | air | asphere |
| 9 | -3.874 | 0.477 | 1.6503 / 21.4 | element 5, asphere |
| 10 | -8.85 | 0.336 | air | asphere |
| 11 | 1.118 | 0.692 | 1.536 / 55.7 | element 6, asphere |
| 12 | 0.989 | 0.611 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.17591 | -1.2477833E-02 | 5.198362E-03 | -1.2933729E-02 | 1.4383859E-02 | -1.0048622E-02 | 3.637245E-03 | -1.24E-03 |
| 2 | 3.1745 | -2.5235995E-02 | -4.7144399E-02 | 3.79711E-02 | 5.415442E-03 | -1.3572694E-02 | 3.22475E-03 | -1.633756E-03 |
| 3 | -2.9114 | 1.302129E-02 | -3.6987024E-02 | 8.273714E-03 | 4.4838512E-02 | -2.4092733E-02 | -1.280846E-03 | -3.25796E-04 |
| 4 | 1230.3 | -1.4439056E-02 | 9.774461E-03 | -1.2877672E-01 | 7.4622827E-02 | 1.4938798E-02 | -1.4690842E-02 | 3.07616E-04 |
| 5 | 9.6957 | -1.2065271E-01 | 3.463642E-03 | -3.6793957E-02 | -3.1845775E-02 | 8.6869443E-02 | -3.116562E-02 | 1.56177E-04 |
| 6 | -14.375 | -1.8460027E-02 | 3.4976338E-02 | -1.2918999E-01 | 1.9533104E-01 | -1.3044308E-01 | 3.2423361E-02 | 8.36504E-04 |
| 7 | -74.663 | -3.0904441E-02 | -1.2528352E-02 | 7.3232049E-02 | -5.6637296E-02 | -1.272498E-03 | 2.57E-02 | -1.31E-02 |
| 8 | 26.854 | -2.2049379E-02 | -6.4707325E-02 | 1.3047201E-01 | -9.7086154E-02 | 4.1563969E-02 | -7.33E-03 | -1.19E-04 |
| 9 | -43.686 | 1.0882482E-01 | -2.9071632E-01 | 3.9538196E-01 | -4.3805247E-01 | 3.05E-01 | -1.16E-01 | 1.81E-02 |
| 10 | -82.501 | -1.0185519E-01 | 2.071644E-01 | -2.625293E-01 | 1.75E-01 | -6.52E-02 | 1.27E-02 | -9.86E-04 |
| 11 | -6.0999 | -1.0185519E-01 | 2.9180597E-02 | -3.471507E-03 | 4.24816E-05 | 4.70635E-05 | 2.76E-06 | -1.04E-06 |
| 12 | -4.8951 | -1.319186E-01 | 1.6899313E-02 | -2.64651E-03 | 1.89E-04 | 2.7E-06 | -7.83E-07 | -7.97E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.337 | mm | 0.0173 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.10185519), so one of the two was probably copied by mistake. With the printed numbers rays off
  the axis do not meet in a sharp point. The other lenses of this applicant from the same time have
  the same fault. The number is as printed.
