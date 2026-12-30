# Zoom lens, 7 elements, 46.8 to 57 mm, f/2.8

- lens: US4185893A/example-iv
- source: US4185893A
- example: EXAMPLE IV in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 46.8 to 57
- f_number: 2.8
- half_field_deg: 25 to 20.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lenses". It has 7 elements
with spherical surfaces only. The focal length is 46.8 to 57 mm at f/2.8, with a half field of 25 to
20.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 46.8 | 2.8 | 25 | 22.64 | 37.225 |
| 2 | 57 | 2.8 | 20.7 | 1.269 | 41.093 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 323.76 | 1.98 | 1.7847 / 26.2 | element 1 |
| 2 | 33.728 | 5.05 | air |  |
| 3 | 277.5 | 1.4 | 1.48749 / 70.1 | element 2 |
| 4 | 55.506 | 0.1 | air |  |
| 5 | 39.396 | 5.62 | 1.80518 / 25.4 | element 3 |
| 6 | 360 | d6 | air |  |
| 7 | 50.752 | 2.6 | 1.7725 / 49.6 | element 4 |
| 8 | -423 | 0.1 | air |  |
| 9 | 19.75 | 3.91 | 1.816 / 46.6 | element 5 |
| 10 | 61.697 | 2.93 | air |  |
| 11 | 157.605 | 2.62 | 1.80518 / 25.4 | element 6 |
| 12 | 14.677 | 13.57 | air |  |
| 13 | 115 | 3.18 | 1.4645 / 66 | element 7 |
| 14 | -35.349 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.8 | mm | 0.187 | printed | EXAMPLE IV in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.225 | mm | 0.16 | printed | EXAMPLE IV in text.md |
| f_2 | focal length | position 2 | 57 | mm | 0.228 | printed | EXAMPLE IV in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.093 | mm | 0.16 | printed | EXAMPLE IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
