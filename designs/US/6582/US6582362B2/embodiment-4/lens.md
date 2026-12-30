# Endoscope objective, 6 elements, 0.97 to 1.01 mm, f/9.55 to 11.72

- lens: US6582362B2/embodiment-4
- source: US6582362B2
- example: Fourth Embodiment in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.97 to 1.01
- f_number: 9.55 to 11.72
- half_field_deg: 65.65 to 50.2
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope that can look at tissue from very near. The image sensor
and the lenses in front of it move to focus on the near object.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | 0.97 | 11 | 9.55 | 65.65 | 0.11 | -0.01869482 |
| 2 | 1.01 | 1.2 | 11.72 | 50.2 | 0.91 | -0.01295125 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1534 | 1.57135 / 52.95 | element 1 |
| 2 | 0.3578 | 0.1678 | air |  |
| 3 | 1.8555 | 0.4111 | 1.80518 / 25.42 | element 2 |
| 4 | infinity | 0.0163 | air |  |
| 5 | infinity | 0.5018 | 1.48749 / 70.23 | element 3 |
| 6 | -0.5889 | 0.1217 | air |  |
| 7 | infinity | 0.5332 | 1.53996 / 59.46 | element 4 |
| 8 | -0.5918 | 0.1775 | 1.80518 / 25.42 | element 5 |
| 9 | -1.1384 | d9 | air |  |
| 10 | 10 | 0.4558 | 1.51633 / 64.14 | element 6 |
| 11 | infinity | 0.0212 | air |  |
| 12 | infinity | 0.9357 | 1.51633 / 64.14 | plate |
| 13 | infinity | 1.0322 | 1.51633 / 64.14 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.97 | mm | 0.006 | printed | Fourth Embodiment in text.md |
| f_2 | focal length | position 2 | 1.01 | mm | 0.006 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the image height is 1 mm.
- d13 is printed as -1.0322. Used here: +1.0322. With it the image lies within 0.04 mm of the last
  surface in both settings, where the image sensor is. With minus it would lie 1.4 mm behind it.
- The heading of the table prints the object distances 10.80 and 1.08, the table itself 11.00 and
  1.20. The table is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
