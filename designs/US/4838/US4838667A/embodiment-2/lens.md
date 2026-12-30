# Projection zoom lens for microfilm, 37.1 to 46 mm, 8 lenses

- lens: US4838667A/embodiment-2
- source: US4838667A
- example: Embodiment 2, table 2 in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 37.1 to 46
- magnification: -0.036 to -0.029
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
| 1 | -0.036 | 1329.24 | 8.5 | 16.5 | 4 |
| 2 | -0.032 | 1332.68 | 12.227 | 9.28 | 3.6 |
| 3 | -0.029 | 1325.85 | 15.975 | 3.447 | 3.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 28.414 | 2.5 | 1.75450 / 32.8 |  |
| 3 | -329.436 | 2.8 | air |  |
| 4 | -20.906 | 2.95 | 1.68300 / 31.5 |  |
| 5 | 35.6 | 3.7 | air |  |
| 6 | 292.812 | 3 | 1.69680 / 56.5 |  |
| 7 | -20.642 | 0.4 | air |  |
| 8 | 69.948 | 1 | 1.67339 / 29.3 |  |
| 9 | 21.906 | 3.2 | 1.60311 / 60.7 |  |
| 10 | -77.765 | d10 | air |  |
| 11 | -24.486 | 2.6 | 1.80518 / 25.4 |  |
| 12 | -20.163 | 5.8 | air |  |
| 13 | -19.926 | 1.25 | 1.72000 / 52.1 |  |
| 14 | 32.432 | 2.7 | 1.66608 / 48.0 |  |
| 15 | -108.543 | d15 | air |  |
| 16 | infinity | 3 | 1.5 | film holder |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46 | mm | 0.18 | printed | below the table |
| f_2 | focal length | position 2 | 41.1 | mm | 0.16 | printed | below the table |
| f_3 | focal length | position 3 | 37.1 | mm | 0.15 | printed | below the table |
| image_1 | distance of the film behind the front of the film holder | position 1 | 3 | mm | 0.25 | printed | table: thickness of the film holder |
| image_2 | distance of the film behind the front of the film holder | position 2 | 3 | mm | 0.25 | printed | table: thickness of the film holder |
| image_3 | distance of the film behind the front of the film holder | position 3 | 3 | mm | 0.25 | printed | table: thickness of the film holder |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The effective F-numbers are 4, 3.6, 3.2. They are on the side of the film.
- The object distances are not printed. They are calculated from the printed magnifications, which
  have only two digits.
- The index of the film holder is not printed. It is taken as 1.5. The film then lies on its back at
  all three positions.
- Aperture: calculated from the printed effective F-numbers, the magnifications and the object
  distances: 11.8 to 12.0 mm at the stop, which is surface 1, at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
