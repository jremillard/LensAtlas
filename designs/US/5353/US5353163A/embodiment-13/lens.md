# Zoom lens, 9 elements, 24.6999 to 46.9997 mm, f/4 to 7.61

- lens: US5353163A/embodiment-13
- source: US5353163A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.6999 to 46.9997
- f_number: 4 to 7.61
- half_field_deg: 40.45 to 25.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 24.6999 to 46.9997 mm at f/4 to 7.61, with a half field
of 40.45 to 25.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 24.6999 | 4 | 40.45 | 12.8 | 6.3472 |
| 2 | 34.9998 | not given | not given | 7.0459 | 19.8374 |
| 3 | 46.9997 | 7.61 | 25.05 | 3.5228 | 35.5542 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.172 | 1.4 | 1.5186 / 70.1 | element 1 |
| 2 | 11.972 | 10 | air |  |
| 3 | 101.444 | 2 | 1.56384 / 60.8 | element 2 |
| 4 | 125.222 | 0.45 | air |  |
| 5 | 15.51 | 3 | 1.60717 / 40.4 | element 3 |
| 6 | -121.711 | 1.5 | air |  |
| 7 | -17.264 | 3.3 | 1.79631 / 40.9 | element 4 |
| 8 | 11.63 | 4.58 | 1.5186 / 70.1 | element 5 |
| 9 | -17.516 | 0.2 | air |  |
| 10 | 36.151 | 2.81 | 1.5168 / 64.1 | element 6 |
| 11 | -16.33 | d11 | air |  |
| 12 | -48.833 | 3 | 1.54814 / 45.9 | element 7 |
| 13 | -21.554 | 0.5 | air |  |
| 14 | -133.247 | 0.8 | 1.713 / 54 | element 8 |
| 15 | 92.156 | 6.3 | air |  |
| 16 | -12.127 | 1 | 1.713 / 54 | element 9 |
| 17 | -42.017 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6999 | mm | 0.0988 | printed | Embodiment 13 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.3472 | mm | 0.1481994 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 34.9998 | mm | 0.14 | printed | Embodiment 13 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 19.8374 | mm | 0.2099988 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 46.9997 | mm | 0.188 | printed | Embodiment 13 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 35.5542 | mm | 0.2819982 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 11 next to it is used.
- Misprint corrected: the index of element 6 is 1.51680, the patent text has 1.51860 with the Abbe
  number 64.1. With 1.51680, the glass with this Abbe number, the printed focal lengths and back
  focus follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
