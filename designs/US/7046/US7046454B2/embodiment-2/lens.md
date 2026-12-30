# Zoom lens, 8 elements, 2.49 to 5.69 mm, f/0.95 to 1.53

- lens: US7046454B2/embodiment-2
- source: US7046454B2
- example: Embodiment 2, tables 5 to 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.49 to 5.69
- f_number: 0.95 to 1.53
- half_field_deg: 56 to 23
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 2.49 to 5.69 mm at f/0.95 to 1.53, with a half field of 56 to
23 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.49 | 0.95 | 56 | 9.93 | 5.46 | 2 | 1.324012 |
| 2 | 5.69 | 1.53 | 23 | 2.11 | 0.85 | 6.61 | 1.30907 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.798 | 0.75 | 1.755 / 52.3 | element 1 |
| 2 | 7.962 | 0.5 | air |  |
| 3 | 9.615 | 0.8 | 1.7552 / 27.5 | element 2 |
| 4 | 5.55 | 3.557 | air |  |
| 5 | -10.5 | 0.64 | 1.497 / 81.6 | element 3 |
| 6 | 9.821 | 2.58 | 1.84666 / 23.8 | element 4 |
| 7 | 64.005 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 11.047 | 2.882 | 1.6968 / 55.5 | element 5 |
| 10 | 74.985 | 0.438 | air |  |
| 11 | 7.821 | 4.739 | 1.497 / 81.6 | element 6 |
| 12 | -19.779 | 0.65 | 1.84666 / 23.8 | element 7 |
| 13 | 8.808 | 0.301 | air |  |
| 14 | 7.124 | 4.265 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -11.945 | d15 | air | asphere |
| 16 | infinity | 3.32 | 1.51633 / 64.1 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 14 | -1.4878057 | -9.808512E-04 | 3.104345E-04 | -3.94231E-04 | 2.909605E-05 | 1.191683E-05 | -3.296691E-06 | -2.360361E-07 | 5.284274E-08 |
| 15 | -3.4098731 | -1.634326E-03 | 1.315548E-03 | -5.586721E-04 | 4.228572E-05 | 3.792502E-06 | 3.222287E-08 | -1.321672E-07 | -1.398418E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.49 | mm | 0.00996 | printed | Embodiment 2, tables 5 to 7 in text.md |
| f_2 | focal length | position 2 | 5.69 | mm | 0.0228 | printed | Embodiment 2, tables 5 to 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
