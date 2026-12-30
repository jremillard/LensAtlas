# Zoom lens, 13 elements, 9 to 27 mm, f/2.8

- lens: US4948234A/embodiment-1
- source: US4948234A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2.8
- half_field_deg: 25 to 9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 9 to 27 mm at f/2.8, with a half field of 25 to 9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 0.6 | 8.079 | 8.211 | 0.2331736 |
| 2 | 15.6 | 2.8 | not given | 6.932 | 3 | 6.958 | 0.2331499 |
| 3 | 27 | 2.8 | 9 | 12.09 | 3.5 | 1.3 | 0.2331747 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.3488 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 15.2153 | 0.6 | air |  |
| 3 | 16.5 | 6 | 1.6968 / 55.52 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | 83.9854 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 8.8284 | d6 | air |  |
| 7 | -16.1232 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 10.1226 | 2 | 1.84666 / 23.78 | element 5 |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 11.0781 | 3.9103 | 1.762 / 40.1 | element 6 |
| 12 | -18.7014 | 0.21 | air |  |
| 13 | -11.4039 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 11.4039 | 1.8261 | air |  |
| 15 | 29.9355 | 3.2 | 1.7725 / 49.66 | element 8 |
| 16 | -12.0531 | 0.15 | air |  |
| 17 | 46.8792 | 2.2 | 1.6968 / 55.52 | element 9 |
| 18 | -60.6872 | 4.95 | air |  |
| 19 | infinity | 9.1 | 1.51633 / 64.15 | element 10 |
| 20 | infinity | 5.1 | 1.54771 / 62.83 | element 11 |
| 21 | infinity | 0.9 | air |  |
| 22 | infinity | 0.7 | 1.51633 / 64.15 | element 12 |
| 23 | infinity | 0.31 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 | element 13 |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 15.6 | mm | 0.0624 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 9.2718), `f_2`
  (calculated 15.169), `f_3` (calculated 26.188). The spaces of all three embodiments give the same
  difference (3 %), and the image stays in place within 0.001 mm. So the tables are right and the
  printed focal lengths are rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
