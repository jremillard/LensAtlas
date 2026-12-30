# Zoom lens, 16 elements, 51.35 to 131.5 mm, f/3.5 to 3.51

- lens: US5760957A/embodiment-1
- source: US5760957A
- example: Embodiment 1, Table 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 51.35 to 131.5
- f_number: 3.5 to 3.51
- half_field_deg: 23.63 to 9.03
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens having the vibration-reduction
function". It has 16 elements with spherical surfaces only. The focal length is 51.35 to 131.5 mm at
f/3.5 to 3.51, with a half field of 23.63 to 9.03 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 51.35 | 3.5 | 23.63 | 2.992 | 27.69 | 9.813 | 40 |
| 2 | 131.5 | 3.51 | 9.03 | 35.463 | 2.814 | 2.218 | 40 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.491 | 1.7 | 1.80518 / 26.35 | element 1 |
| 2 | 48.975 | 8 | 1.67025 / 57.53 | element 2 |
| 3 | 210.967 | 0.1 | air |  |
| 4 | 75.858 | 5 | 1.67003 / 47.07 | element 3 |
| 5 | 711.073 | d5 | air |  |
| 6 | -685.698 | 1.25 | 1.6968 / 55.6 | element 4 |
| 7 | 22.818 | 5 | air |  |
| 8 | -167.967 | 1.15 | 1.78797 / 47.47 | element 5 |
| 9 | 87.063 | 0.5 | air |  |
| 10 | 35.974 | 3.1 | 1.80518 / 25.35 | element 6 |
| 11 | 178.497 | d11 | air |  |
| 12 | -51.445 | 1.2 | 1.67003 / 47.07 | element 7 |
| 13 | 76.788 | 2.95 | 1.6727 / 32.17 | element 8 |
| 14 | -171.013 | d14 | air |  |
| 15 | 182.17 | 3.25 | 1.713 / 53.93 | element 9 |
| 16 | -62.274 | 0.1 | air |  |
| 17 | 53.4 | 5 | 1.56384 / 60.69 | element 10 |
| 18 | -69.343 | 1.1 | 1.79631 / 40.9 | element 11 |
| 19 | 264.636 | 0.1 | air |  |
| 20 | 24.845 | 5.6 | 1.51823 / 58.9 | element 12 |
| 21 | -892.532 | 1 | air |  |
| 22 | -257.253 | 2 | 1.79504 / 28.56 | element 13 |
| 23 | 38.392 | 10.15 | air |  |
| 24 | 117.099 | 3 | 1.516 / 64.1 | element 14 |
| 25 | -98.961 | 20.85 | air |  |
| 26 | -18.176 | 2 | 1.67003 / 47.07 | element 15 |
| 27 | -31.73 | 0.1 | air |  |
| 28 | 800.124 | 4.55 | 1.66755 / 41.96 | element 16 |
| 29 | -66.515 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51.35 | mm | 0.205 | printed | Embodiment 1, Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40 | mm | 0.3081 | printed | Embodiment 1, Table 1 in text.md |
| f_2 | focal length | position 2 | 131.5 | mm | 0.526 | printed | Embodiment 1, Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40 | mm | 0.789 | printed | Embodiment 1, Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the aperture stop between the third group and the fourth group, in the space behind
  surface 14. Its distance is not printed.
- The third group moves sideways to steady the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
