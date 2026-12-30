# Zoom lens, embodiment 1

- lens: US5636061A/embodiment-1
- source: US5636061A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.4 to 100.6
- f_number: 4.15 to 10.5
- half_field_deg: 28.8 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens". It has 7 elements
with spherical surfaces only. The focal length is 39.4 to 100.6 mm at f/4.15 to 10.5, with a half
field of 28.8 to 12.2 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.4 | 4.15 | 28.8 | 15.993 | 8.5 |
| 2 | 100.6 | 10.5 | 12.2 | 3.2 | 69.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.266 | 1.66 | 1.60342 / 38 | element 1 |
| 2 | 24.714 | 2.27 | air |  |
| 3 | -17.399 | 5.44 | 1.8045 / 39.6 | element 2 |
| 4 | 17.399 | 2.89 | 1.56883 / 56 | element 3 |
| 5 | -17.399 | 0.1 | air |  |
| 6 | 27.752 | 3.12 | 1.5168 / 64.2 | element 4 |
| 7 | -27.752 | d7 | air |  |
| 8 | -33.333 | 2.28 | 1.62588 / 35.7 | element 5 |
| 9 | -16.149 | 2.49 | air |  |
| 10 | -16.149 | 0.88 | 1.713 / 53.9 | element 6 |
| 11 | -95.436 | 3.6 | air |  |
| 12 | -13.638 | 0.8 | 1.5168 / 64.2 | element 7 |
| 13 | -28.873 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.4 | mm | 0.158 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.2364 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 100.6 | mm | 0.402 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 69.19 | mm | 0.6036 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the aperture between the two groups, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
