# Zoom lens, 8 elements, 7.5 to 21 mm, f/2.8 to 3.7

- lens: US4973143A/embodiment-2
- source: US4973143A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 21
- f_number: 2.8 to 3.7
- half_field_deg: 28 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements with
spherical surfaces only. The focal length is 7.5 to 21 mm at f/2.8 to 3.7, with a half field of 28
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
| 1 | 7.5 | 2.8 | 28 | 37.736 | 8.996 | 9.171413 |
| 2 | 12 | not given | not given | 15.325 | 6.291 | 11.87656 |
| 3 | 21 | 3.7 | 11 | 2 | 1 | 17.16709 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3057 | 2 | 1.6968 / 55.52 | element 1 |
| 2 | 14.02 | 5 | air |  |
| 3 | 77.3397 | 1.2 | 1.6968 / 55.52 | element 2 |
| 4 | 18.5807 | 1.1912 | air |  |
| 5 | 15.0373 | 3 | 1.69895 / 30.12 | element 3 |
| 6 | 23.0339 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 9.1606 | 3.714 | 1.6968 / 55.52 | element 4 |
| 9 | 31.8439 | 0.6508 | air |  |
| 10 | 13.8934 | 3.8284 | 1.6968 / 55.52 | element 5 |
| 11 | 39.7805 | 1.5 | air |  |
| 12 | -9.6488 | 2.6875 | 1.74077 / 27.79 | element 6 |
| 13 | 8.0819 | 1.5 | air |  |
| 14 | 210.5635 | 2.4101 | 1.6968 / 55.52 | element 7 |
| 15 | -15.5752 | 0.1624 | air |  |
| 16 | 11.3543 | 2 | 1.6968 / 55.52 | element 8 |
| 17 | -177.4587 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.03 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 7.7199), `f_3`
  (calculated 20.37). The spaces of all three embodiments give exactly the same focal lengths (7.72,
  12.00 and 20.37 mm), so the tables are right and the printed values are rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
