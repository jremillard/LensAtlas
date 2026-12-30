# Zoom lens, 7 elements, 11 mm, f/2.17

- lens: US8879163B2/embodiment-2
- source: US8879163B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 2.17
- half_field_deg: 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capturing apparatus". It has 7
elements and 8 aspheric surfaces. The focal length is 11 mm at f/2.17, with a half field of 16.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.498 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -110.454 | 0.5 | 1.851348 / 40.1045 | element 1, asphere |
| 2 | 15.03499 | 3.9411 | air | asphere |
| 3 | 21.49011 | 2.1157 | 2.0027 / 19.317 | element 2 |
| 4 | 39.67512 | 25.869 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 11.75962 | 3.0547 | 1.77376 / 47.167 | element 3, asphere |
| 7 | 94.45513 | 0.1002 | air | asphere |
| 8 | 16.30057 | 3.77 | 1.83481 / 42.7207 | element 4 |
| 9 | -21.0978 | 0.86 | 1.7552 / 27.5305 | element 5 |
| 10 | 6.94401 | 3.2232 | air |  |
| 11 | 9.579 | 3.45 | 1.5346 / 56 | element 6, asphere |
| 12 | 13.32798 | 5.7905 | air | asphere |
| 13 | 62.62126 | 3.05 | 1.592014 / 67.0227 | element 7, asphere |
| 14 | -24.8983 | 5.0452 | air | asphere |
| 15 | infinity | 0.3 | 1.516798 / 64.1983 |  |
| 16 | infinity | 0.15 | air |  |
| 17 | infinity | 0.5 | 1.556708 / 58.5624 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.023218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.83319E-05 | 3.15801E-07 | -1.45353E-09 | 2.65225E-12 |
| 2 | 0 | -3.39541E-05 | 2.14132E-07 | 1.36911E-10 | -3.86307E-12 |
| 6 | 0 | -4.21694E-05 | 8.44814E-07 | -1.83608E-08 | 7.71375E-10 |
| 7 | 0 | 2.07416E-05 | 1.38833E-06 | -1.19613E-08 | 9.04958E-10 |
| 11 | 0 | 5.19941E-05 | 2.21802E-06 | 1.94324E-08 | -3.25262E-10 |
| 12 | 0 | 2.24462E-04 | 3.68776E-06 | 5.0145E-08 | -1.19309E-09 |
| 13 | 0 | 2.94109E-05 | -5.33553E-08 | -1.25101E-08 | 1.34971E-10 |
| 14 | 0 | 7.3162E-05 | -8.70522E-07 | -5.5416E-09 | 1.15957E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.0001 | mm | 0.044 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
