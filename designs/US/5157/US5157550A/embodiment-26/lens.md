# Zoom lens, 9 elements, 7 to 28 mm, f/2.8

- lens: US5157550A/embodiment-26
- source: US5157550A
- example: Embodiment 26, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 28
- f_number: 2.8
- half_field_deg: 31.15 to 7.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 9 elements
and 2 aspheric surfaces. The focal length is 7 to 28 mm at f/2.8, with a half field of 31.15 to 7.8
degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 31.15 | 27.898 | 0.6 | 1.6 | 11.331205 |
| 2 | 14 | 2.8 | not given | 7.991 | 10.349 | 11.758 | 11.331355 |
| 3 | 28 | 2.8 | 7.8 | 0.6 | 0.6 | 28.898 | 11.331201 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.9788 | 1 | 1.6968 / 56.49 | element 1 |
| 2 | 12.8493 | 4 | air | asphere |
| 3 | -20.8212 | 1 | 1.6968 / 56.49 | element 2 |
| 4 | -858.0492 | 0.7 | air |  |
| 5 | -60.4314 | 1.8 | 1.80518 / 25.43 | element 3 |
| 6 | -28.3267 | d6 | air |  |
| 7 | 92.1138 | 2.6 | 1.72916 / 54.68 | element 4 |
| 8 | -52.8923 | d8 | air |  |
| 9 | 21.7443 | 1 | 1.80518 / 25.43 | element 5 |
| 10 | 12.7098 | 5.6 | 1.6968 / 56.49 | element 6 |
| 11 | -101.6235 | d11 | air |  |
| 12 | -5.8905 | 1.3 | 1.72916 / 54.68 | element 7 |
| 13 | -6.5936 | 0.8 | air |  |
| 14 | infinity | 5.0758 | air | stop |
| 15 | 9.726 | 1 | 1.7847 / 26.22 | element 8, asphere |
| 16 | 5.243 | 0.9 | air |  |
| 17 | 8.2226 | 2.4 | 1.7725 / 49.66 | element 9 |
| 18 | 161.8048 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.516E-05 | -4.2311E-07 | 5.0898E-10 |
| 15 | 0 | 3.0929E-04 | 1.8672E-05 | -1.1931E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | lens table of Embodiment 26 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.15 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 26 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Embodiment 26 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | lens table of Embodiment 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
