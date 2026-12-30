# Zoom attachment of cylinder lenses, 3 groups, 0.75 to 1 times in width

- lens: US6188833B1/embodiment-1
- source: US6188833B1
- example: Embodiment 1, tables 1 and 2
- type: afocal converter
- elements: 6
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 6
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An attachment for a video camera, by Canon, that squeezes or stretches the picture in width only. So
a wide picture fits a sensor of the old 4 : 3 shape and a second one in front of the projector makes
it wide again. Two of its three groups of cylinder lenses move, so the shape of the picture changes
without steps.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. All surfaces are
  cylinders here: the second radius is infinite.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image: surface 10, plane.

| position | D1 | D2 | angular magnification |
|---|---|---|---|
| 1 | 2.47 | 18.39 | 0.75 |
| 2 | 6.88 | 17.09 | 0.8 |
| 3 | 10.77 | 15.8 | 0.85 |
| 4 | 14.22 | 14.5 | 0.9 |
| 5 | 17.31 | 13.21 | 0.95 |
| 6 | 20.09 | 11.91 | 1 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 71.8194, x: infinity | 9.8 | 1.60311 / 60.7 | element 1 |
| 2 | toroid | y: -87.7793, x: infinity | 3.1 | 1.7552 / 27.5 | cemented |
| 3 | toroid | y: -447.896, x: infinity | D1 | air |  |
| 4 | toroid | y: -57.9667, x: infinity | 5.2 | 1.80518 / 25.4 | element 2 |
| 5 | toroid | y: -25.763, x: infinity | 2 | 1.51633 / 64.1 | cemented |
| 6 | toroid | y: 21.71638, x: infinity | D2 | air |  |
| 7 | toroid | y: -338.091, x: infinity | 2.5 | 1.62004 / 36.3 | element 3 |
| 8 | toroid | y: 37.56563, x: infinity | 7.6 | 1.58313 / 59.4 | cemented |
| 9 | toroid | y: -40.2518, x: infinity | 0 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | angular magnification in the YZ plane | position 1, small angles | 0.75 |  | 0.004 | printed | table 2 |
| m_2 | angular magnification in the YZ plane | position 2, small angles | 0.8 |  | 0.004 | printed | table 2 |
| m_3 | angular magnification in the YZ plane | position 3, small angles | 0.85 |  | 0.004 | printed | table 2 |
| m_4 | angular magnification in the YZ plane | position 4, small angles | 0.9 |  | 0.004 | printed | table 2 |
| m_5 | angular magnification in the YZ plane | position 5, small angles | 0.95 |  | 0.004 | printed | table 2 |
| m_6 | angular magnification in the YZ plane | position 6, small angles | 1 |  | 0.004 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All surfaces are cylinders, curved only in the YZ plane, the plane that lies along the width of
  the picture. In the other plane the lens is a stack of flat plates.
- Angular magnification: at all 6 settings the table gives the printed value within 0.0003, and the
  light leaves parallel within 0.01 mrad for a ray 1 mm off the axis. The printed focal lengths of
  the three groups (120, -37, 84 mm) come out too.
- The same lens turned round is used in the projector to widen the picture again.
- The table was read by an AI from the text of the patent and traced before it was taken.
