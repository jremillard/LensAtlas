# Zoom lens, 6 elements, 6.53 to 18.62 mm, f/2.85 to 5.54

- lens: US7453651B2/embodiment-11
- source: US7453651B2
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.53 to 18.62
- f_number: 2.85 to 5.54
- half_field_deg: 35.78 to 14.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 6 aspheric surfaces. The focal length is 6.53 to 18.62 mm at f/2.85 to 5.54, with
a half field of 35.78 to 14.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.53 | 2.85 | 35.785 | 11.87 | 8.08 | 0.78 | 0.508495 |
| 2 | 11.03 | 3.87 | 22.93 | 5.64 | 9.4 | 3.2 | 0.503109 |
| 3 | 18.62 | 5.54 | 14.135 | 1.76 | 11.87 | 6.5 | 0.518525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.555 | 0.72 | 1.8208 / 42.71 | element 1, asphere |
| 2 | 4.963 | 2.29 | air | asphere |
| 3 | 9.306 | 1.16 | 1.94595 / 17.98 | element 2 |
| 4 | 14.402 | d4 | air |  |
| 5 | 7.337 | 1.82 | 1.5225 / 62.3 | element 3, asphere |
| 6 | -6.921 | 1.42 | air | asphere |
| 7 | -14.459 | 0.79 | 2.1312 / 24.07 | element 4 |
| 8 | 34.369 | 1.24 | air |  |
| 9 | -16.691 | 1.21 | 1.53172 / 48.87 | element 5 |
| 10 | -5.203 | d10 | air |  |
| 11 | -18.207 | 1.2 | 1.5247 / 56.24 | element 6, asphere |
| 12 | 34.022 | d12 | air | asphere |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 4.13083E-04 | -4.83873E-05 | 2.33841E-06 | -5.78318E-08 | 6.1214E-10 |
| 2 | 0 | -1.2086E-04 | -7.21766E-05 | 5.59379E-07 | 6.10667E-08 | -3.89134E-09 |
| 5 | 0 | -8.35685E-04 | -2.88843E-05 | 2.78967E-07 | 4.6262E-08 | 0 |
| 6 | 0 | 1.12264E-03 | -3.69323E-05 | 2.07708E-06 | 0 | 0 |
| 11 | 0 | -6.37919E-03 | -8.68521E-04 | 1.75763E-04 | -1.81334E-05 | 6.69964E-07 |
| 12 | 0 | -7.30892E-03 | -2.10278E-05 | 2.87743E-05 | -2.65878E-06 | 7.84503E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.53 | mm | 0.0261 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 11.03 | mm | 0.0441 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 18.62 | mm | 0.0745 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
