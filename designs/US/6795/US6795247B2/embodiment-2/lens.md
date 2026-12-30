# Telescope for image-stabilized binoculars

- lens: US6795247B2/embodiment-2
- source: US6795247B2
- example: Embodiment 2
- type: afocal telescope
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One side of a binocular whose erecting prism is held still in space while the housing shakes. The
objective has a positive front group and a weak negative rear lens, which moves to focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 32.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.12 | 7 | 1.516797 |  |
| 2 | -56.32 | 2 | 1.581437 |  |
| 3 | -224.13 | 28.25 | air |  |
| 4 | -281.8 | 2 | 1.516797 |  |
| 5 | 486.51 | 28.49 | air |  |
| 6 | infinity | 37.18 | 1.620037 | erecting prism, unfolded |
| 7 | infinity | 0.8 | air |  |
| 8 | infinity | 58.58 | 1.568830 | erecting prism, unfolded |
| 9 | infinity | 54.37 | air |  |
| 10 | infinity | 4.89 | air | image made by the objective |
| 11 | -55.65 | 1.6 | 1.784713 |  |
| 12 | 32.76 | 3 | air |  |
| 13 | infinity | 5.5 | 1.620407 |  |
| 14 | -26.14 | 0.4 | air |  |
| 15 | 43.42 | 5.7 | 1.696800 |  |
| 16 | -43.42 | 0.4 | air |  |
| 17 | 24.76 | 8.5 | 1.696800 |  |
| 18 | -24.76 | 1.6 | 1.784713 |  |
| 19 | infinity |  | air |  |

Materials are given by their index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fo | focal length of the objective, surfaces 1 to 9 | object at infinity | 192.07 | mm | 0.77 | printed | table 2 |
| fo1 | focal length of the front group of the objective, surfaces 1 to 3 | in air | 135.29 | mm | 1.08 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the table prints a diameter D' of 32 mm of the objective.
- The focal length of the eyepiece calculated from the table is 16.06 mm, so the angular
  magnification is 12.0. The patent does not print it.
- The table prints 47.37 mm for the space behind surface 9. The rest of the table puts the image of
  the objective 54.36 mm behind that surface, and the same eyepiece with 54.37 mm stands in
  embodiment 1. With 54.37 mm the light leaves the eyepiece parallel, with 47.37 mm it does not. So
  54.37 is used.
- The two prisms are listed as plane blocks. The reflections are not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
