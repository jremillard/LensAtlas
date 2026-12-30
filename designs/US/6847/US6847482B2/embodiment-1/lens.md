# Binocular with internal focusing

- lens: US6847482B2/embodiment-1
- source: US6847482B2
- example: Numerical Embodiment 1
- type: afocal telescope
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- half_field_deg: 8.0
- wavelength_um: 0.5876
- reading: AI

## Description

One side of a binocular with erecting prisms. The first prism stands in front of the objective, the
second one behind its front group. The weak rear group of the objective moves to focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 15 mm
  for drawings.
- Half field: 8 degrees.
- Image plane: none, the light leaves parallel.

| position | object distance | d7 | d9 |
|---|---|---|---|
| 1 | infinity | 14.94 | 24.8 |
| 2 | 1500 | 26.89 | 12.85 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 31.28 | 1.56883 / 56.3 | erecting prism, unfolded |
| 2 | infinity | 1 | air |  |
| 3 | 59.264 | 3.87 | 1.51633 / 64.1 |  |
| 4 | -26.478 | 1.6 | 1.62004 / 36.3 |  |
| 5 | -67.614 | 3 | air |  |
| 6 | infinity | 54.21 | 1.51633 / 64.1 | erecting prism, unfolded |
| 7 | infinity | d7 | air |  |
| 8 | -14.3 | 8 | 1.78472 / 25.7 |  |
| 9 | -16.72 | d9 | air |  |
| 10 | -250 | 5.5 | 1.49176 / 57.4 | asphere |
| 11 | -27.363 | 0.5 | air |  |
| 12 | 116.372 | 1.5 | 1.84666 / 23.8 |  |
| 13 | 24.611 | 10.96 | 1.58913 / 61.2 |  |
| 14 | -24.611 | 0.5 | air |  |
| 15 | 23.839 | 5.61 | 1.58913 / 61.2 |  |
| 16 | -150 |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -8.14E-05 | -2.53E-07 | 1.14E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fO_f2 | focal length of the whole objective (surfaces 1 to 9) divided by that of its rear group (surfaces 8 and 9) | object at infinity | 0.31 |  | 0.01 | printed | table 4, condition 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the eyepiece calculated from the table is 17.05 mm, so the angular
  magnification is 5.00. The patent does not print it.
- Object distance in position 2: the text gives it in m and does not say from which surface; it is
  counted from surface 1 here.
- Object distance in position 2: the text prints 1.2 m for this embodiment. With 1.5 m, as in the
  other two, the image of the objective falls exactly on the focus of the eyepiece (within 0.001
  mm); with 1.2 m it misses it by 1.4 mm. So 1.5 m is used.
- The prisms are listed as plane blocks. The reflections are not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
