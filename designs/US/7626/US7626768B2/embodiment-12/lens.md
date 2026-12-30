# Zoom lens, 8 elements, 7.5 to 21.38 mm, f/1.96 to 3.74

- lens: US7626768B2/embodiment-12
- source: US7626768B2
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 21.38
- f_number: 1.96 to 3.74
- half_field_deg: 32.11 to 11.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 8 elements and 4 aspheric surfaces. The focal length is 7.5 to 21.38 mm at f/1.96 to 3.74, with
a half field of 32.11 to 11.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 1.96 | 32.11 | 14 | 5.39 | 0.65 | 0.477754 |
| 2 | 12.66 | 2.64 | 19.72 | 6.13 | 6.38 | 3.49 | 0.487495 |
| 3 | 21.38 | 3.74 | 11.91 | 1.15 | 9.37 | 6.5 | 0.487855 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.549 | 1.41 | 1.9211 / 22.4 | element 1, asphere |
| 2 | 8.142 | 2.25 | air | asphere |
| 3 | 10.099 | 1.85 | 1.94595 / 17.98 | element 2 |
| 4 | 26.525 | 1.78 | air |  |
| 5 | -11.762 | 0.6 | 1.72916 / 54.66 | element 3 |
| 6 | -166.667 | d6 | air |  |
| 7 | 8.538 | 1.96 | 1.56907 / 71.3 | element 4 |
| 8 | infinity | 0.1 | air |  |
| 9 | 7.083 | 2.15 | 1.497 / 81.61 | element 5 |
| 10 | 33.148 | 2.11 | air |  |
| 11 | -22.428 | 0.6 | 1.9211 / 22.4 | element 6 |
| 12 | 11.132 | 1.49 | air | asphere |
| 13 | 12.933 | 1.8 | 1.5927 / 35.45 | element 7 |
| 14 | -11.41 | d14 | air |  |
| 15 | -6.312 | 0.8 | 1.5247 / 56.24 | element 8, asphere |
| 16 | -9.596 | d16 | air |  |
| 17 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 18 | infinity | 0.64 | air |  |
| 19 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.23589E-04 | -2.32953E-05 | 4.76324E-07 | -4.68996E-09 | 2.0033E-11 |
| 2 | 0 | 9.18013E-04 | -1.56289E-05 | -3.09049E-07 | 2.31994E-08 | -2.15404E-10 |
| 12 | 0 | 1.06746E-03 | 4.78234E-06 | 5.17213E-07 | -3.58877E-09 | 0 |
| 15 | 0 | 1.48298E-04 | 4.39621E-05 | -4.3151E-06 | 2.34094E-07 | -4.28919E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 12.66 | mm | 0.0506 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 21.38 | mm | 0.0855 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
