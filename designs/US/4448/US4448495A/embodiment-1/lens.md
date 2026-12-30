# Zoom lens, 13 elements, 50 to 135 mm, f/3.5

- lens: US4448495A/embodiment-1
- source: US4448495A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 50 to 135
- f_number: 3.5
- half_field_deg: 24.3 to 8.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens system capable of very close range
photography". It has 13 elements with spherical surfaces only. The focal length is 50 to 135 mm at
f/3.5, with a half field of 24.3 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | object distance | d5 | d11 | d14 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 50 | 24.3 | infinity | 1.762 | 32.445 | 7.286 | 40.454 |
| 2 | 135 | 8.8 | infinity | 37.798 | 3.146 | 0.55 | 40.454 |
| 3 | not given | not given | 424.276 | 6.45 | 35.681 | 9.05 | 40.454 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1.752 | 1.80518 / 25.5 | element 1 |
| 2 | 55.327 | 8 | 1.6779 / 55.5 | element 2 |
| 3 | 280.5 | 0.103 | air |  |
| 4 | 70.672 | 5.2 | 1.67003 / 47.2 | element 3 |
| 5 | 475.687 | d5 | air |  |
| 6 | -628.76 | 1.29 | 1.6968 / 55.6 | element 4 |
| 7 | 22.563 | 4.566 | air |  |
| 8 | -266.087 | 1.191 | 1.6583 / 57.3 | element 5 |
| 9 | 73.045 | 0.496 | air |  |
| 10 | 32.767 | 2.978 | 1.80518 / 25.5 | element 6 |
| 11 | 102.146 | d11 | air |  |
| 12 | -45.846 | 0.6 | 1.67025 / 57.5 | element 7 |
| 13 | 104 | 3.2 | 1.6223 / 53.1 | element 8 |
| 14 | -103.464 | d14 | air |  |
| 15 | 87.999 | 4.502 | 1.62299 / 58.1 | element 9 |
| 16 | -54.817 | 0.1 | air |  |
| 17 | 29.301 | 6.503 | 1.52 / 70.1 | element 10 |
| 18 | -62.753 | 2.001 | 1.79504 / 28.4 | element 11 |
| 19 | 139.868 | 35.507 | air |  |
| 20 | -17.098 | 2 | 1.67003 / 47.2 | element 12 |
| 21 | -26.311 | 0.1 | air |  |
| 22 | -1064 | 4 | 1.6228 / 56.9 | element 13 |
| 23 | -53.091 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50 | mm | 0.2 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.454 | mm | 0.3 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 135 | mm | 0.54 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.454 | mm | 0.81 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the thickness of surface 19 is 35.507, the
  patent text has 25.507. With this number the printed focal lengths and the printed back focus of
  40.454 follow.
- Position 3 is the setting for very close objects, "R = 0.6 m". R is taken as the distance from the
  object to the image, so the object distance is 424.276. The image then lies 40.23 behind the last
  surface, the printed distance is 40.454.
- The table was read by an AI from the text of the patent and traced before it was taken.
