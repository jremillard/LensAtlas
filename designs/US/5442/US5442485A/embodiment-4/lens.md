# Zoom lens, 17 elements, 29.379 to 131.192 mm, f/4.65 to 5.8

- lens: US5442485A/embodiment-4
- source: US5442485A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.379 to 131.192
- f_number: 4.65 to 5.8
- half_field_deg: 36.36 to 9.36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements and
1 aspheric surface. The focal length is 29.379 to 131.192 mm at f/4.65 to 5.8, with a half field of
36.36 to 9.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d24 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29.379 | 4.65 | 36.36 | 0.904 | 17.107 | 14.907 | 4.254 | 38.93913 |
| 2 | 62.548 | 5.1 | 19.08 | 13.243 | 9.933 | 6.289 | 2.808 | 61.47527 |
| 3 | 131.192 | 5.8 | 9.36 | 30.063 | 4.512 | 1 | 1 | 82.53466 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 275.212 | 1.1 | 1.80518 / 25.43 | element 1 |
| 2 | 88.6146 | 0.875 | air |  |
| 3 | 92.1584 | 6.77 | 1.6583 / 57.33 | element 2 |
| 4 | -238.727 | 0.12 | air |  |
| 5 | 49.1163 | 5.03 | 1.497 / 81.61 | element 3 |
| 6 | 151.0029 | d6 | air |  |
| 7 | 168.9757 | 1.1 | 1.81554 / 44.36 | element 4 |
| 8 | 22.0975 | 4.9029 | air |  |
| 9 | -534.9234 | 1.1 | 1.7859 / 44.18 | element 5 |
| 10 | 45.143 | 0.15 | air |  |
| 11 | 32.754 | 3.85 | 1.84666 / 23.88 | element 6 |
| 12 | 188.2317 | 0.626 | air |  |
| 13 | 1765.2482 | 1.1 | 1.734 / 51.49 | element 7 |
| 14 | 87.7367 | d14 | air |  |
| 15 | -18.7475 | 1.1 | 1.58267 / 46.33 | element 8 |
| 16 | 68.5179 | 2.35 | 1.80518 / 25.43 | element 9 |
| 17 | -46.7268 | 1.65 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 102.5939 | 3.09 | 1.618 / 63.38 | element 10 |
| 20 | -64.8356 | 0.12 | air |  |
| 21 | 31.2917 | 5.75 | 1.51823 / 58.96 | element 11 |
| 22 | -35.6773 | 0.415 | air |  |
| 23 | -34.277 | 1.85 | 1.80518 / 25.43 | element 12 |
| 24 | 382.8081 | d24 | air |  |
| 25 | 43.738 | 7.6 | 1.51602 / 56.8 | element 13 |
| 26 | -90.8442 | 2.9322 | air |  |
| 27 | 42.2201 | 1.25 | 1.83481 / 42.72 | element 14 |
| 28 | 19.4966 | 1.0293 | air |  |
| 29 | 25.2414 | 4 | 1.617 / 62.79 | element 15 |
| 30 | 200.0658 | 0.75 | air |  |
| 31 | 1099.631 | 5.6 | 1.56732 / 42.83 | element 16 |
| 32 | -21.5864 | 0.3637 | air |  |
| 33 | -20.7789 | 1.35 | 1.788 / 47.38 | element 17, asphere |
| 34 | -851.0572 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 33 | 0 | -5.1715E-06 | 1.0745E-08 | 1.5928E-11 | -6.8475E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.379 | mm | 0.118 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 62.548 | mm | 0.25 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 131.192 | mm | 0.525 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the patent text has 2ω = 8.72 degrees for position 3. A digit is lost. The
  other three examples have 18.72 at the same focal length, a half field of 9.36.
- The table was read by an AI from the text of the patent and traced before it was taken.
