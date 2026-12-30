# Photographic lens, 4 elements, 100 mm, f/3.5

- lens: US4836665A/embodiment-2
- source: US4836665A
- example: Embodiment 2 in text.md
- type: photographic lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Nikon Corporation from the patent "Objective lens". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.565 | 8.608 | 1.744 / 45.06 | element 1 |
| 2 | 69.379 | 3.055 | air |  |
| 3 | -141.814 | 3.332 | 1.71736 / 29.48 | element 2 |
| 4 | 29.647 | 3.332 | air |  |
| 5 | 66.804 | 7.775 | 1.76684 / 46.76 | element 3 |
| 6 | -33.811 | 2.499 | 1.5168 / 64.12 | element 4 |
| 7 | -185.944 | 81.14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 81.14 | mm | 0.6 | printed | Embodiment 2 in text.md |
| f_g1 | focal length, surfaces 1 to 2 |  | 63.397 | mm | 0.2536 | printed | lens table of Embodiment 2 in text.md |
| f_g2 | focal length, surfaces 3 to 4 |  | -33.907 | mm | 0.1356 | printed | lens table of Embodiment 2 in text.md |
| f_g3 | focal length, surfaces 5 to 7 |  | 47.495 | mm | 0.19 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 7 is -185.944, the patent
  text has -85.944. With this number the printed focal lengths of the lens and of the last group and
  the printed back focus follow.
- Stop: the text says that it is behind the last lens. The distance is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
