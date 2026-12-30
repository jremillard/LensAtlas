# Zoom lens, embodiment 2

- lens: US5636061A/embodiment-2
- source: US5636061A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.4 to 100.59
- f_number: 4.15 to 10.5
- half_field_deg: 28.8 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens". It has 7 elements
with spherical surfaces only. The focal length is 39.4 to 100.59 mm at f/4.15 to 10.5, with a half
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
| 1 | 39.4 | 4.15 | 28.8 | 15.481 | 9.2 |
| 2 | 100.59 | 10.5 | 12.2 | 3.2 | 70.23 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.853 | 1.4 | 1.60342 / 38 | element 1 |
| 2 | 24.277 | 2.18 | air |  |
| 3 | -17.06 | 5.5 | 1.8045 / 39.6 | element 2 |
| 4 | 17.06 | 3 | 1.56883 / 56 | element 3 |
| 5 | -17.06 | 0.1 | air |  |
| 6 | 27.691 | 2.53 | 1.5168 / 64.2 | element 4 |
| 7 | -27.691 | d7 | air |  |
| 8 | -35.692 | 2.33 | 1.62004 / 36.3 | element 5 |
| 9 | -16.109 | 2.36 | air |  |
| 10 | -16.109 | 1 | 1.713 / 53.9 | element 6 |
| 11 | -90.342 | 3.33 | air |  |
| 12 | -13.885 | 1.2 | 1.5168 / 64.2 | element 7 |
| 13 | -34.484 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.4 | mm | 0.158 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.2 | mm | 0.2364 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 100.59 | mm | 0.402 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 70.23 | mm | 0.60354 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints r2 = 24.777. With 24.277 both focal lengths and both image distances come out as
  printed (39.398 and 100.58 instead of 38.38 and 95.32), so 24.277 is used.
- The text puts the aperture between the two groups, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
