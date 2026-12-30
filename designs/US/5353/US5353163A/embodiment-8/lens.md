# Zoom lens, 9 elements, 24.7 to 47 mm, f/4 to 7.61

- lens: US5353163A/embodiment-8
- source: US5353163A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 47
- f_number: 4 to 7.61
- half_field_deg: 40.85 to 25.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 24.7 to 47 mm at f/4 to 7.61, with a half field of
40.85 to 25.2 degrees. The table gives 3 positions.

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
| 1 | 24.7 | 4 | 40.85 | 12.4919 | 5.6032 |
| 2 | 35 | not given | not given | 6.8478 | 19.4303 |
| 3 | 47 | 7.61 | 25.2 | 3.3921 | 35.5397 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.662 | 1.4 | 1.5186 / 70.1 | element 1 |
| 2 | 9.559 | 5.94 | air |  |
| 3 | 100.989 | 2 | 1.56384 / 60.8 | element 2 |
| 4 | 1184.828 | 0.45 | air |  |
| 5 | 14.417 | 3 | 1.60717 / 40.4 | element 3 |
| 6 | -63.718 | 1.5 | air |  |
| 7 | -20.049 | 3.3 | 1.79631 / 40.9 | element 4 |
| 8 | 10.814 | 4.58 | 1.5186 / 70.1 | element 5 |
| 9 | -18.051 | 0.2 | air |  |
| 10 | 46.58 | 2.81 | 1.5186 / 70.1 | element 6 |
| 11 | -15.354 | d11 | air |  |
| 12 | -139.781 | 4 | 1.67003 / 47.1 | element 7 |
| 13 | -16.243 | 0.5 | air |  |
| 14 | -18.624 | 1.3 | 1.7481 / 52.3 | element 8 |
| 15 | 174.141 | 6 | air |  |
| 16 | -11.049 | 1.2 | 1.77279 / 49.4 | element 9 |
| 17 | -20.995 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.6032 | mm | 0.1482 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 19.4303 | mm | 0.21 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 35.5397 | mm | 0.282 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 11 next to it is used.
- The text prints the thickness of surface 7 as "3 30" (taken as 3.30) and calls the last surface 15
  a second time (17 here).
- The table was read by an AI from the text of the patent and traced before it was taken.
