# Camera lens, 7 elements, 24.038 mm, f/2.07

- lens: US7227694B2/embodiment-2
- source: US7227694B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.038
- f_number: 2.07
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Large aperture wide-angle lens and camera
including large aperture wide-angle lens". It has 7 elements and 4 aspheric surfaces. The focal
length is 24.038 mm at f/2.07, with a half field of 41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.9663 | 0.7 | 1.64769 / 33.8 | element 1 |
| 2 | 17.067 | 0.1 | air |  |
| 3 | 12.9706 | 2.357 | 1.83481 / 42.7 | element 2 |
| 4 | 44.3656 | 0.24 | air |  |
| 5 | 12.9705 | 2.592 | 1.755 / 52.3 | element 3 |
| 6 | 285.6641 | 1.348 | air |  |
| 7 | infinity | 0.952 | air | stop |
| 8 | -48.8547 | 1 | 1.80518 / 25.4 | element 4, asphere |
| 9 | 786.6191 | 0.687 | air | asphere |
| 10 | -66.8617 | 5.157 | 1.72916 / 54.7 | element 5 |
| 11 | -8.8918 | 0.325 | air |  |
| 12 | -6.4481 | 1.835 | 1.49023 / 57.5 | element 6, asphere |
| 13 | -9.1797 | 4.708 | air | asphere |
| 14 | -8.5018 | 1 | 1.53172 / 48.9 | element 7 |
| 15 | -43.7486 | 9.49916 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | -1.0823796 | -9.3001766E-06 | -1.3006444E-04 | 2.0496026E-05 | -7.7840725E-07 | 1.0761839E-06 | -2.7179305E-08 | -2.8556182E-08 |
| 9 | -1.1753559 | -6.1817895E-05 | 2.472028E-04 | 2.4490749E-05 | 9.6305039E-07 | 1.5394581E-06 | 9.5417823E-09 | -2.0860561E-08 |
| 12 | -1.7396049 | -2.3001951E-04 | 8.924563E-05 | -1.5441178E-05 | -9.1490877E-07 | -9.7602312E-08 | 2.5252042E-08 | 2.3585694E-09 |
| 13 | 0.3145055 | 2.5040253E-04 | 3.6725526E-04 | 2.5978329E-05 | -3.5964841E-06 | -5.2302006E-07 | 4.3743313E-08 | 7.3712288E-09 |

| surface | A10 |
|---|---|
| 8 | -2.8768881E-10 |
| 9 | -3.9700251E-10 |
| 12 | -4.4441539E-10 |
| 13 | -8.1498257E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.038 | mm | 0.0962 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
