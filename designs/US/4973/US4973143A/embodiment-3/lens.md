# Zoom lens, 7 elements, 7.5 to 21 mm, f/2.8 to 3.9

- lens: US4973143A/embodiment-3
- source: US4973143A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 21
- f_number: 2.8 to 3.9
- half_field_deg: 28 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 7 elements with
spherical surfaces only. The focal length is 7.5 to 21 mm at f/2.8 to 3.9, with a half field of 28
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

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 |
|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.8 | 28 | 36.617 | 8.89 | 9.222119 |
| 2 | 12 | not given | not given | 15.448 | 6.22 | 11.89162 |
| 3 | 21 | 3.9 | 11 | 3 | 1 | 17.11201 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.515 | 2 | 1.6968 / 55.52 | element 1 |
| 2 | 12.7143 | 5 | air |  |
| 3 | 115.2348 | 1.2 | 1.6968 / 55.52 | element 2 |
| 4 | 16.9099 | 1.2716 | air |  |
| 5 | 14.5437 | 3 | 1.6727 / 32.1 | element 3 |
| 6 | 29.3162 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 9.4048 | 9.1895 | 1.6968 / 55.52 | element 4 |
| 9 | -63.0975 | 1 | air |  |
| 10 | -9.3636 | 1.4285 | 1.6727 / 32.1 | element 5 |
| 11 | 9.5615 | 0.7 | air |  |
| 12 | 25.143 | 3 | 1.6968 / 55.52 | element 6 |
| 13 | -22.5982 | 0.1624 | air |  |
| 14 | 16.5896 | 5.7135 | 1.6968 / 55.52 | element 7 |
| 15 | -107.093 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.03 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 7.7199), `f_3`
  (calculated 20.37). The spaces of all three embodiments give exactly the same focal lengths (7.72,
  12.00 and 20.37 mm), so the tables are right and the printed values are rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
