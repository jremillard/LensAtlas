# Zoom lens, 13 elements, 70 to 210 mm, f/4

- lens: US4641928A/embodiment-4
- source: US4641928A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 70 to 210
- f_number: 4
- half_field_deg: 17.8 to 5.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kokagu K. K. from the patent "Four-group telephoto zoom lens". It has 13
elements with spherical surfaces only. The focal length is 70 to 210 mm at f/4, with a half field of
17.8 to 5.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 70 | 4 | 17.8 | 1.334 | 30.664 | 23.204 | 40.953 |
| 2 | 210 | 4 | 5.7 | 48.813 | 0.082 | 6.307 | 40.953 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.282 | 1.6 | 1.80518 / 25.36 | element 1 |
| 2 | 70.8 | 8.5 | 1.5168 / 64.12 | element 2 |
| 3 | -1000 | 0.1 | air |  |
| 4 | 92 | 6.5 | 1.5168 / 64.12 | element 3 |
| 5 | -1503.739 | d5 | air |  |
| 6 | -914.793 | 2.8 | 1.7552 / 27.64 | element 4 |
| 7 | -78 | 1 | 1.77279 / 49.44 | element 5 |
| 8 | 50.4 | 4.2 | air |  |
| 9 | -53.551 | 1 | 1.6516 / 58.54 | element 6 |
| 10 | 40 | 3.5 | 1.80518 / 25.36 | element 7 |
| 11 | 181.772 | d11 | air |  |
| 12 | 135 | 5.2 | 1.65844 / 50.84 | element 8 |
| 13 | -33.3 | 1.2 | 1.80518 / 25.36 | element 9 |
| 14 | -71.469 | d14 | air |  |
| 15 | 35.2 | 5.3 | 1.62041 / 60.35 | element 10 |
| 16 | 366.262 | 1.9 | air |  |
| 17 | -204 | 2 | 1.80518 / 25.36 | element 11 |
| 18 | 516.558 | 46.6 | air |  |
| 19 | -20 | 2.3 | 1.77279 / 49.44 | element 12 |
| 20 | -36.519 | 0.2 | air |  |
| 21 | 82.964 | 5 | 1.51454 / 54.62 | element 13 |
| 22 | -89.58 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.953 | mm | 0.42 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 210 | mm | 0.84 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.953 | mm | 1.26 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not place it. Surface 17, in the fourth lens group, is a guess: with it the
  full field gets through the lens at both ends and the image is sharp.
- The radius of surface 16 is printed with a minus sign. With a plus sign the printed focal length
  of the front part of the last group, f_41, and all other values follow; the text has the same
  extra sign in Embodiments 4, 5 and 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
