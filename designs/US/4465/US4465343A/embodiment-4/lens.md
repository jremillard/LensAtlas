# Zoom lens, 8 elements, 36 to 68.2 mm, f/3.5

- lens: US4465343A/embodiment-4
- source: US4465343A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.2
- f_number: 3.5
- half_field_deg: 31 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
with spherical surfaces only. The focal length is 36 to 68.2 mm at f/3.5, with a half field of 31 to
17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 31 | 39.46 | 4.65 | 42.47969 |
| 2 | 51.6 | 23 | 14.69 | 7.5 | 50.28313 |
| 3 | 68.2 | 17.5 | 0.7 | 10.84 | 58.67035 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 241.252 | 4.2 | 1.66998 / 39.2 | element 1 |
| 2 | -202.85 | 0.1 | air |  |
| 3 | -3617.179 | 2 | 1.78831 / 47.3 | element 2 |
| 4 | 27.121 | 9.93 | air |  |
| 5 | 31.809 | 3.3 | 1.80518 / 25.4 | element 3 |
| 6 | 43.503 | d6 | air |  |
| 7 | 39.369 | 4.5 | 1.6779 / 53.4 | element 4 |
| 8 | 1799.033 | 0.15 | air |  |
| 9 | 27.633 | 3.6 | 1.67 / 57.1 | element 5 |
| 10 | 81.582 | 5 | air |  |
| 11 | -95.559 | 3.74 | 1.75 / 25.1 | element 6 |
| 12 | 24.342 | 3 | air |  |
| 13 | 321.805 | 3.2 | 1.77551 / 37.9 | element 7 |
| 14 | -40.404 | d14 | air |  |
| 15 | 107.066 | 3 | 1.5168 / 64.1 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | Embodiment 4 in text.md |
| f_g1 | focal length, surfaces 1 to 6 |  | -69.935 | mm | 0.2797 | printed | lens table of Embodiment 4 in text.md |
| f_g2 | focal length, surfaces 7 to 14 |  | 48.544 | mm | 0.1942 | printed | lens table of Embodiment 4 in text.md |
| f_g3 | focal length, surfaces 15 to 16 |  | 207.171 | mm | 0.8287 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are 0.4 to 0.5 % above the printed ones, while the printed focal
  lengths of the three groups follow exactly.
- The radius of surface 8 is printed as "1.799.033". It is read as 1799.033.
- The table was read by an AI from the text of the patent and traced before it was taken.
