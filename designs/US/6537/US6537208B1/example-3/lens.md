# Magnifying endoscope objective with moving image sensor, example 3

- lens: US6537208B1/example-3
- source: US6537208B1
- example: Example 3 in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.056
- f_number: 10.558
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical imaging system with
movable solid-state imaging device for focus control". It has 7 elements with spherical surfaces
only. The focal length is 1.056 mm at f/10.558. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d10 | d15 |
|---|---|---|---|---|---|
| 1 | 1.056 | 7.326 | 10.558 | 0.2031 | -0.007060263 |
| 2 | 1.056 | 0.814 | not given | 1.3757 | -0.02359029 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1534 | 1.57135 / 52.95 | element 1 |
| 2 | 0.3578 | 0.1678 | air |  |
| 3 | 1.8555 | 0.4111 | 1.80518 / 25.42 | element 2 |
| 4 | infinity | 0.0163 | air |  |
| 5 | infinity | 0.5081 | 1.48749 / 70.23 | element 3 |
| 6 | -0.5889 | 0.1217 | air |  |
| 7 | infinity | 0.5332 | 1.53996 / 59.46 | element 4 |
| 8 | -0.5918 | 0.1775 | 1.80518 / 25.42 | element 5 |
| 9 | -1.1384 | 0 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.01 | air |  |
| 12 | infinity | 2 | 1.51633 / 64.14 | element 6 |
| 13 | infinity | 0.5672 | 1.51633 / 64.14 | element 7 |
| 14 | infinity | 0 | air |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.056 | mm | 0.00422 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 1.056 | mm | 0.00422 | printed | Example 3 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | the table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 1.0509), `f_2`
  (calculated 1.0509). The printed focal lengths are rounded or belong to slightly other spaces.
- Scaled so that the image height is 1 mm. Position 1 is the far object, position 2 the near one;
  the image sensor moves.
- The aperture stop is not marked in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
