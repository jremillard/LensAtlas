# Zoom lens, embodiment 3

- lens: US5636061A/embodiment-3
- source: US5636061A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.1 to 100.6
- f_number: 4.15 to 10.5
- half_field_deg: 28.8 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Zoom lens". It has 7 elements
with spherical surfaces only. The focal length is 39.1 to 100.6 mm at f/4.15 to 10.5, with a half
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
| 1 | 39.1 | 4.15 | 28.8 | 15.45 | 9.06 |
| 2 | 100.6 | 10.5 | 12.2 | 3.2 | 70.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.696 | 1.3 | 1.60342 / 38 | element 1 |
| 2 | 24.132 | 2.1 | air |  |
| 3 | -17.015 | 5.5 | 1.8045 / 39.6 | element 2 |
| 4 | 17.015 | 3 | 1.56883 / 56 | element 3 |
| 5 | -17.015 | 0.1 | air |  |
| 6 | 27.688 | 2.49 | 1.5168 / 64.2 | element 4 |
| 7 | -27.688 | d7 | air |  |
| 8 | -33.762 | 2.18 | 1.62588 / 35.7 | element 5 |
| 9 | -16.089 | 2.46 | air |  |
| 10 | -16.089 | 1 | 1.713 / 53.9 | element 6 |
| 11 | -94.844 | 3.49 | air |  |
| 12 | -13.622 | 1 | 1.5168 / 64.2 | element 7 |
| 13 | -30.996 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.06 | mm | 0.2346 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 100.6 | mm | 0.402 | printed | Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 70.37 | mm | 0.6036 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints d12 = 1.200. With 1.000 the wide-angle focal length and image distance come out
  as printed (39.102 and 9.062 instead of 39.175 and 8.967), so 1.000 is used.
- The text puts the aperture between the two groups, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
