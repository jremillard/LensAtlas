# Zoom lens, 7 elements, 6.44 to 18.35 mm, f/2.88 to 5.27

- lens: US7453651B2/embodiment-7
- source: US7453651B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.44 to 18.35
- f_number: 2.88 to 5.27
- half_field_deg: 36.65 to 13.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 6 aspheric surfaces. The focal length is 6.44 to 18.35 mm at f/2.88 to 5.27, with
a half field of 36.65 to 13.1 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.44 | 2.88 | 36.645 | 16.1 | 5.74 | 0.484798 |
| 2 | 10.87 | 3.77 | 22.215 | 7.19 | 9.78 | 0.502689 |
| 3 | 18.35 | 5.27 | 13.1 | 1.9 | 16.68 | 0.462383 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.121 | 1.45 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 6.038 | 2.27 | air | asphere |
| 3 | 11.799 | 1.72 | 1.94595 / 17.98 | element 2 |
| 4 | 19.351 | d4 | air |  |
| 5 | 8.335 | 1.41 | 1.497 / 81.61 | element 3 |
| 6 | -35.112 | 0.54 | air |  |
| 7 | 5.883 | 1.36 | 1.5225 / 62.3 | element 4, asphere |
| 8 | 11.725 | 1.88 | air | asphere |
| 9 | 12.132 | 0.61 | 2.0017 / 20.6 | element 5 |
| 10 | 5.079 | 2.92 | air |  |
| 11 | 9.311 | 1.29 | 1.5927 / 35.45 | element 6 |
| 12 | -58.051 | d12 | air |  |
| 13 | -19.713 | 1.06 | 1.5247 / 56.24 | element 7, asphere |
| 14 | -80.766 | 0.3 | air | asphere |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.8905E-04 | -6.3356E-06 | 5.48211E-07 | -1.24422E-08 | 9.66414E-11 |
| 2 | 0 | -6.90989E-04 | -2.27591E-05 | 9.80775E-07 | -1.60974E-08 | -2.94067E-10 |
| 7 | 0 | 2.51158E-05 | -1.02262E-05 | 9.35076E-08 | 0 | 0 |
| 8 | 0 | 6.17417E-04 | -1.06365E-05 | 6.94253E-07 | 0 | 0 |
| 13 | 0 | -9.48491E-03 | 3.79894E-04 | -1.24162E-05 | 0 | 0 |
| 14 | 0 | -9.35721E-03 | 4.15636E-04 | -9.30074E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.44 | mm | 0.0258 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 10.87 | mm | 0.0435 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 18.35 | mm | 0.0734 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
