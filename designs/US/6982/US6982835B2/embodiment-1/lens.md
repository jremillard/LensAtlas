# Zoom lens, 13 elements, 5.18 to 49.5 mm, f/1.45 to 1.89

- lens: US6982835B2/embodiment-1
- source: US6982835B2
- example: Embodiment 1, tables 1 to 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 49.5
- f_number: 1.45 to 1.89
- half_field_deg: 31.75 to 3.41
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Four-group zoom lens". It has 13 elements and 4
aspheric surfaces. The focal length is 5.18 to 49.5 mm at f/1.45 to 1.89, with a half field of 31.75
to 3.41 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 1.45 | 31.75 | 0.65 | 29.24 | 4.49 | 0 | 8.423832 |
| 2 | 27.34 | 1.55 | 6.195 | 23.29 | 6.6 | 1.13 | 3.36 | 8.420084 |
| 3 | 49.5 | 1.89 | 3.41 | 28.67 | 1.22 | 3.41 | 1.08 | 8.421662 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 856.256 | 1.35 | 1.834 / 37.2 | element 1 |
| 2 | 33.873 | 8.49 | 1.43875 / 95 | element 2 |
| 3 | -63.709 | 0.12 | air |  |
| 4 | 33.499 | 5 | 1.62041 / 60.3 | element 3 |
| 5 | 223.511 | 0.2 | air |  |
| 6 | 50.757 | 2.78 | 1.51742 / 52.4 | element 4 |
| 7 | 367.291 | d7 | air |  |
| 8 | -476.376 | 0.8 | 1.834 / 37.2 | element 5 |
| 9 | 9.057 | 3.42 | air |  |
| 10 | -22.812 | 0.84 | 1.51823 / 59 | element 6 |
| 11 | 10.79 | 3.22 | 1.84666 / 23.8 | element 7 |
| 12 | 62.554 | d12 | air |  |
| 13 | infinity | 0.8 | air | stop |
| 14 | 52.976 | 1.63 | 1.6935 / 53.2 | element 8, asphere |
| 15 | 682.019 | 0.2 | air | asphere |
| 16 | 23.771 | 2.1 | 1.51633 / 64.1 | element 9 |
| 17 | 61.861 | d17 | air |  |
| 18 | 15.273 | 4.2 | 1.497 / 81.6 | element 10 |
| 19 | -51.085 | 2.71 | air |  |
| 20 | -40.536 | 0.99 | 1.7552 / 27.5 | element 11 |
| 21 | 11.563 | 0.99 | air |  |
| 22 | 33.741 | 2.41 | 1.58913 / 61.2 | element 12 |
| 23 | -19.009 | 0.69 | air |  |
| 24 | 14.48 | 4.17 | 1.5725 / 57.8 | element 13, asphere |
| 25 | -57.024 | d25 | air | asphere |
| 26 | infinity | 4 | 1.51633 / 64.1 | plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.019 | -1.742168E-04 | -1.931318E-06 | -7.238758E-09 | -3.412288E-10 |
| 15 | 0.001 | -1.51203E-04 | -1.528933E-06 | -1.196156E-08 | -9.4564E-11 |
| 24 | -0.032 | -1.04334E-05 | -6.251838E-07 | 0 | 0 |
| 25 | -0.017 | -5.277589E-05 | -1.097028E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 27.34 | mm | 0.109 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_3 | focal length | position 3 | 49.5 | mm | 0.198 | printed | Embodiment 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
