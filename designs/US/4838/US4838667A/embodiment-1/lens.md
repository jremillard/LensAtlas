# Projection zoom lens for microfilm, 34.3 to 46 mm, 8 lenses

- lens: US4838667A/embodiment-1
- source: US4838667A
- example: Embodiment 1, table 1 in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 34.3 to 46
- magnification: -0.036 to -0.026
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens that throws microfilm onto the screen of a reader, by Minolta. The aperture stop stands
in front of the first lens and moves with the first group, so the illumination of the film stays
simple. The table runs from the screen to the film. From the patent "Zoom lens system for use in
microfilm projection apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter 12.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | magnification | object distance | d10 | d15 | effective F-number |
|---|---|---|---|---|---|
| 1 | -0.036 | 1328.48 | 5.6 | 19.9 | 4 |
| 2 | -0.03 | 1357.04 | 10.053 | 10.222 | 3.4 |
| 3 | -0.026 | 1362.51 | 14.537 | 3 | 3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 26.269 | 2.3 | 1.75450 / 32.8 |  |
| 3 | -311.893 | 2.6 | air |  |
| 4 | -19.551 | 2.7 | 1.68300 / 31.5 |  |
| 5 | 33.256 | 3.4 | air |  |
| 6 | 272.15 | 2.8 | 1.69680 / 56.5 |  |
| 7 | -19.267 | 0.4 | air |  |
| 8 | 62.642 | 0.9 | 1.67339 / 29.3 |  |
| 9 | 20.159 | 3 | 1.60311 / 60.7 |  |
| 10 | -74.207 | d10 | air |  |
| 11 | -22.632 | 2.4 | 1.80518 / 25.4 |  |
| 12 | -18.547 | 5.4 | air |  |
| 13 | -18.028 | 1.2 | 1.72000 / 52.1 |  |
| 14 | 45.156 | 2.5 | 1.66608 / 48.0 |  |
| 15 | -107.56 | d15 | air |  |
| 16 | infinity | 3 | 1.5 | film holder |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46 | mm | 0.18 | printed | below the table |
| f_2 | focal length | position 2 | 39.3 | mm | 0.16 | printed | below the table |
| f_3 | focal length | position 3 | 34.3 | mm | 0.14 | printed | below the table |
| image_1 | distance of the film behind the front of the film holder | position 1 | 3 | mm | 0.25 | printed | table: thickness of the film holder |
| image_2 | distance of the film behind the front of the film holder | position 2 | 3 | mm | 0.25 | printed | table: thickness of the film holder |
| image_3 | distance of the film behind the front of the film holder | position 3 | 3 | mm | 0.25 | printed | table: thickness of the film holder |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The effective F-numbers are 4, 3.4, 3. They are on the side of the film.
- The object distances are not printed. They are calculated from the printed magnifications, which
  have only two digits.
- The index of the film holder is not printed. It is taken as 1.5. The film then lies on its back at
  all three positions.
- Aperture: calculated from the printed effective F-numbers, the magnifications and the object
  distances: 11.8 to 12.0 mm at the stop, which is surface 1, at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
