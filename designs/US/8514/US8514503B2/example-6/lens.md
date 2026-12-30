# Miniature camera lens, 4 elements, 4.383 mm, f/2.82

- lens: US8514503B2/example-6
- source: US8514503B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.383
- f_number: 2.82
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens, imaging apparatus and
information terminal apparatus". It has 4 elements and 8 aspheric surfaces. The focal length is
4.383 mm at f/2.82.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.144 | 0.811 | 1.531 / 55.35 | element 1, asphere |
| 2 | 77.158 | 0.105 | air | asphere |
| 3 | 4.65 | 0.479 | 1.614 / 25.3 | element 2, asphere |
| 4 | 2.922 | 0.861 | air | asphere |
| 5 | -25.222 | 0.722 | 1.531 / 55.35 | element 3, asphere |
| 6 | -2.171 | 0.571 | air | asphere |
| 7 | -3122.258 | 0.49 | 1.51 / 56.45 | element 4, asphere |
| 8 | 1.41 | 0.7 | air | asphere |
| 9 | infinity | 0.145 | 1.516 / 64.14 |  |
| 10 | infinity | 0.095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.20852254 | -7.31995176E-03 | 3.27280446E-02 | -8.04421565E-02 | -3.78786428E-03 | 1.41331892E-01 | -1.23639636E-01 | -5.04518003E-02 |
| 2 | -96 | -1.41214182E-03 | -2.57447608E-01 | 4.70260226E-02 | 1.03952131E-02 | 4.51540961E-02 | -3.06004637E-02 | 1.2964458E-01 |
| 3 | -49.1598152 | -2.45883669E-02 | -9.79237139E-02 | -1.57946674E-01 | 1.26063937E-01 | -2.86298543E-03 | 3.91443876E-02 | 1.85269706E-01 |
| 4 | -9.32233935 | 3.21839616E-02 | -1.17983495E-01 | 1.92888913E-01 | -1.39044794E-01 | -3.34316856E-02 | 7.11058907E-02 | 8.22190242E-02 |
| 5 | -10.79535353 | 1.9860064E-02 | -5.8685419E-02 | 3.92338205E-02 | 6.00006279E-02 | -8.20207315E-02 | -1.16395229E-02 | 5.16888731E-02 |
| 6 | -41.0660728 | -2.04285211E-01 | 2.25232868E-02 | 8.87074807E-02 | -2.42952872E-02 | -1.4906585E-02 | 4.4881622E-03 | 7.38476502E-03 |
| 7 | -90 | -1.94538083E-01 | -2.72844684E-02 | -7.32319335E-03 | 1.94275995E-02 | 1.18578716E-02 | -2.36709077E-03 | -1.2698409E-03 |
| 8 | -7.55869342 | -1.08121263E-01 | 2.65223774E-02 | -2.00435829E-02 | 2.34648529E-02 | -1.48236564E-02 | 2.11370806E-03 | 1.41315581E-03 |

| surface | A10 |
|---|---|
| 1 | 4.60376783E-02 |
| 2 | -1.13452931E-01 |
| 3 | -1.64947677E-01 |
| 4 | -6.63104059E-02 |
| 5 | -2.03427427E-02 |
| 6 | -3.02754658E-03 |
| 7 | -1.24037723E-05 |
| 8 | -4.32614715E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.383 | mm | 0.0175 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
