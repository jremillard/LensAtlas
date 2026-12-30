# Zoom lens, 12 elements, 28.8 to 102.5 mm, f/3.6 to 4.65

- lens: US4871239A/embodiment-9
- source: US4871239A
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 102.5
- f_number: 3.6 to 4.65
- half_field_deg: 36.67 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system for minimal lens
system length and minimal aberrations". It has 12 elements and 2 aspheric surfaces. The focal length
is 28.8 to 102.5 mm at f/3.6 to 4.65, with a half field of 36.67 to 11.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 36.67 | 0.89 | 14.637 | 7.2 | 39.12083 |
| 2 | 50 | 4.1 | 23.365 | 10.327 | 8.245 | 5.4 | 51.31313 |
| 3 | 102.5 | 4.65 | 11.9 | 24.529 | 2 | 4.4 | 62.55581 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.001 | 1.7 | 1.84666 / 23.63 | element 1 |
| 2 | 56 | 6.2 | 1.58913 / 61.11 | element 2 |
| 3 | 2123.502 | 0.1 | air |  |
| 4 | 37.818 | 6 | 1.58913 / 61.11 | element 3 |
| 5 | 125.842 | d5 | air |  |
| 6 | 91.484 | 1.3 | 1.807 / 39.71 | element 4, asphere |
| 7 | 14.418 | 6.35 | air |  |
| 8 | -40.127 | 1 | 1.78831 / 47.32 | element 5 |
| 9 | 53.786 | 0.467 | air |  |
| 10 | 27.857 | 5 | 1.78472 / 25.75 | element 6 |
| 11 | -33.118 | 1.94 | air |  |
| 12 | -20.485 | 1 | 1.713 / 53.93 | element 7 |
| 13 | -621.427 | d13 | air |  |
| 14 | 29.605 | 2.983 | 1.713 / 53.93 | element 8 |
| 15 | -65.517 | 0.221 | air |  |
| 16 | 20.839 | 4.7 | 1.5725 / 57.54 | element 9 |
| 17 | -25.013 | 0.2 | air |  |
| 18 | -23.111 | 1.97 | 1.80741 / 31.59 | element 10 |
| 19 | 23.742 | d19 | air |  |
| 20 | 39.013 | 6 | 1.62588 / 35.74 | element 11 |
| 21 | -18.744 | 1.646 | air |  |
| 22 | -21.575 | 1.287 | 1.80518 / 25.43 | element 12, asphere |
| 23 | -103.778 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 3.8765E-06 | 0 | 0 | 0 | 0 |
| 22 | 0 | -3.0018E-05 | -9.6656E-08 | -3.3133E-10 | 2.9618E-12 | -2.0786E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints the shortest focal length as 28.6. The table gives 28.80, the value that the
  other embodiments print, so 28.8 is used here.
- The image distance is not printed.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
