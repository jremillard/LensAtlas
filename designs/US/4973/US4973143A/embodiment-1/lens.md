# Zoom lens, 8 elements, 7.5 to 21 mm, f/2.8 to 3.8

- lens: US4973143A/embodiment-1
- source: US4973143A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 21
- f_number: 2.8 to 3.8
- half_field_deg: 28 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 7.5 to 21 mm at f/2.8 to 3.8, with a half field of 28
to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d17 |
|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.8 | 28 | 35.067 | 9.63 | 8.494197 |
| 2 | 12 | not given | not given | 14.039 | 6.71 | 11.41399 |
| 3 | 21 | 3.8 | 11 | 2 | 1 | 17.12388 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.0634 | 2 | 1.6968 / 55.52 | element 1 |
| 2 | 12.4405 | 5 | air |  |
| 3 | 296.6035 | 1.2 | 1.6968 / 55.52 | element 2 |
| 4 | 19.3348 | 1.1585 | air |  |
| 5 | 14.887 | 3 | 1.6727 / 32.1 | element 3 |
| 6 | 28.1741 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 10.7625 | 8.9766 | 1.6968 / 55.52 | element 4 |
| 9 | -499.0286 | 0.7432 | air |  |
| 10 | -12.4986 | 0.9165 | 1.72825 / 28.46 | element 5 |
| 11 | -31.3845 | 2.9753 | air |  |
| 12 | 75.6562 | 1.6403 | 1.72825 / 28.46 | element 6 |
| 13 | 8.7092 | 1 | air |  |
| 14 | 60.7969 | 2 | 1.6968 / 55.52 | element 7 |
| 15 | -24.9633 | 0.1583 | air |  |
| 16 | 9.9638 | 6.2952 | 1.6968 / 55.52 | element 8 |
| 17 | 60 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.03 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 7.72), `f_3`
  (calculated 20.37). The spaces of all three embodiments give exactly the same focal lengths (7.72,
  12.00 and 20.37 mm), so the tables are right and the printed values are rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
