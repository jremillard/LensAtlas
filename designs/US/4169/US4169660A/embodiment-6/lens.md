# Zoom lens, 10 elements, 100 to 190.975 mm, f/3.5

- lens: US4169660A/embodiment-6
- source: US4169660A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 190.975
- f_number: 3.5
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Wide-angle zoom lens system". It has 10 elements
with spherical surfaces only. The focal length is 100 to 190.975 mm at f/3.5, with a half field of
31 degrees at the shortest focal length. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d19 |
|---|---|---|---|---|---|
| 1 | 100 | 3.5 | 31 | 91.158 | 118.757 |
| 2 | 137.404 | 3.5 | not given | 39.1274 | 144.577 |
| 3 | 190.975 | 3.5 | not given | 0.1063 | 181.577 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 243.195 | 22.8 | 1.60311 / 60.7 | element 1 |
| 2 | -800.7 | 1.9 | air |  |
| 3 | -3010.471 | 4.2 | 1.6968 / 55.6 | element 2 |
| 4 | 67.127 | 18.9 | air |  |
| 5 | 640.572 | 4.2 | 1.713 / 53.9 | element 3 |
| 6 | 165.485 | 15.8 | air |  |
| 7 | 105.477 | 10.8 | 1.74077 / 27.7 | element 4 |
| 8 | 211.185 | d8 | air |  |
| 9 | 198.813 | 12.5 | 1.52 / 70.1 | element 5 |
| 10 | -294.505 | 0.3 | air |  |
| 11 | 78.865 | 13 | 1.52 / 70.1 | element 6 |
| 12 | 449.942 | 0.3 | air |  |
| 13 | 54.224 | 11 | 1.52 / 70.1 | element 7 |
| 14 | 89.348 | 10.8 | air |  |
| 15 | 443.432 | 4.2 | 1.80518 / 25.5 | element 8 |
| 16 | 47.494 | 16.6 | air |  |
| 17 | 232.021 | 2.8 | 1.6516 / 58.5 | element 9 |
| 18 | 207.251 | 7.8 | 1.61293 / 36.9 | element 10 |
| 19 | -127.066 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 118.757 | mm | 0.6 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 137.404 | mm | 0.55 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 144.577 | mm | 0.824424 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 190.975 | mm | 0.764 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 181.577 | mm | 1.14585 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With 4.3 instead of the printed 4.2 for thickness 15 the focal lengths would be right to 0.005
  percent. As printed they are 0.1 percent off, so the printed value is given.
- The printed focal lengths of the two groups (-166.40 and 114.87) follow from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
