# Zoom lens, 12 elements, 5.18 to 49.46 mm, f/1.45 to 1.91

- lens: US6982835B2/embodiment-2
- source: US6982835B2
- example: Embodiment 2, tables 5 to 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 49.46
- f_number: 1.45 to 1.91
- half_field_deg: 31.885 to 3.405
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Four-group zoom lens". It has 12 elements and 4
aspheric surfaces. The focal length is 5.18 to 49.46 mm at f/1.45 to 1.91, with a half field of
31.885 to 3.405 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 1.45 | 31.885 | 0.65 | 28.89 | 6.7 | 0 | 7.998576 |
| 2 | 27.32 | 1.55 | 6.2 | 22.98 | 6.56 | 3.81 | 2.9 | 7.999412 |
| 3 | 49.46 | 1.91 | 3.405 | 28.34 | 1.19 | 6.52 | 0.18 | 8.009702 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8125.1 | 1.35 | 1.834 / 37.2 | element 1 |
| 2 | 33.61 | 8.33 | 1.43875 / 95 | element 2 |
| 3 | -57.37 | 0.12 | air |  |
| 4 | 32.9 | 4.87 | 1.62041 / 60.3 | element 3 |
| 5 | 253.37 | 0.2 | air |  |
| 6 | 49.83 | 2.59 | 1.51742 / 52.4 | element 4 |
| 7 | 338.71 | d7 | air |  |
| 8 | -383.86 | 0.8 | 1.834 / 37.2 | element 5 |
| 9 | 9.1 | 3.4 | air |  |
| 10 | -23.1 | 0.85 | 1.51823 / 59 | element 6 |
| 11 | 10.83 | 3.08 | 1.84666 / 23.8 | element 7 |
| 12 | 67.39 | d12 | air |  |
| 13 | infinity | 0.8 | air | stop |
| 14 | 33.16 | 1.86 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -754.63 | d15 | air | asphere |
| 16 | 14.62 | 4.2 | 1.58913 / 61.2 | element 9 |
| 17 | -63.93 | 2.74 | air |  |
| 18 | -54.28 | 0.99 | 1.80518 / 25.4 | element 10 |
| 19 | 10.6 | 0.94 | air |  |
| 20 | 31.13 | 2.36 | 1.62041 / 60.3 | element 11 |
| 21 | -19.88 | 0.75 | air |  |
| 22 | 13.55 | 4.21 | 1.5725 / 57.8 | element 12, asphere |
| 23 | -85.54 | d23 | air | asphere |
| 24 | infinity | 4 | 1.51633 / 64.1 | plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.018419 | -1.218316E-04 | -1.957565E-06 | -7.637551E-09 | -1.069077E-09 |
| 15 | 0.0014184 | -1.074279E-04 | -9.034067E-07 | -4.730818E-08 | -2.125315E-10 |
| 22 | -0.0806646 | 6.854133E-06 | 6.563995E-08 | 0 | 0 |
| 23 | -0.0166604 | -6.678519E-05 | -8.487965E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | Embodiment 2, tables 5 to 7 in text.md |
| f_2 | focal length | position 2 | 27.32 | mm | 0.109 | printed | Embodiment 2, tables 5 to 7 in text.md |
| f_3 | focal length | position 3 | 49.46 | mm | 0.198 | printed | Embodiment 2, tables 5 to 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
