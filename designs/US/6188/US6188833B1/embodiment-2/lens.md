# Zoom attachment of cylinder lenses, 3 groups, 0.75 to 1.33 times in width

- lens: US6188833B1/embodiment-2
- source: US6188833B1
- example: Embodiment 2, tables 3 and 4
- type: afocal converter
- elements: 6
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 8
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
| 1 | 5.82 | 47.89 | 0.75 |
| 2 | 11.32 | 44.59 | 0.8 |
| 3 | 20.49 | 37.99 | 0.9 |
| 4 | 27.82 | 31.39 | 1 |
| 5 | 33.82 | 24.79 | 1.1 |
| 6 | 38.82 | 18.19 | 1.2 |
| 7 | 43.05 | 11.59 | 1.3 |
| 8 | 44.32 | 9.39 | 1.33 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 98.08418, x: infinity | 11.5 | 1.51633 / 64.1 | element 1 |
| 2 | toroid | y: -71.0265, x: infinity | 3 | 1.64769 / 33.8 | cemented |
| 3 | toroid | y: -258.048, x: infinity | D1 | air |  |
| 4 | toroid | y: -100.477, x: infinity | 4.8 | 1.7552 / 27.5 | element 2 |
| 5 | toroid | y: -37.6789, x: infinity | 2.2 | 1.62041 / 60.3 | cemented |
| 6 | toroid | y: 56.38868, x: infinity | D2 | air |  |
| 7 | toroid | y: 275.5261, x: infinity | 6.5 | 1.51633 / 64.1 | element 3 |
| 8 | toroid | y: -48.6223, x: infinity | 2.8 | 1.64769 / 33.8 | cemented |
| 9 | toroid | y: -96.1938, x: infinity | 0 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | angular magnification in the YZ plane | position 1, small angles | 0.75 |  | 0.004 | printed | table 4 |
| m_2 | angular magnification in the YZ plane | position 2, small angles | 0.8 |  | 0.004 | printed | table 4 |
| m_3 | angular magnification in the YZ plane | position 3, small angles | 0.9 |  | 0.004 | printed | table 4 |
| m_4 | angular magnification in the YZ plane | position 4, small angles | 1 |  | 0.004 | printed | table 4 |
| m_5 | angular magnification in the YZ plane | position 5, small angles | 1.1 |  | 0.004 | printed | table 4 |
| m_6 | angular magnification in the YZ plane | position 6, small angles | 1.2 |  | 0.004 | printed | table 4 |
| m_7 | angular magnification in the YZ plane | position 7, small angles | 1.3 |  | 0.004 | printed | table 4 |
| m_8 | angular magnification in the YZ plane | position 8, small angles | 1.33 |  | 0.004 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All surfaces are cylinders, curved only in the YZ plane, the plane that lies along the width of
  the picture. In the other plane the lens is a stack of flat plates.
- Angular magnification: at all 8 settings the table gives the printed value within 0.0003, and the
  light leaves parallel within 0.01 mrad for a ray 1 mm off the axis. The printed focal lengths of
  the three groups (170, -66, 170 mm) come out too.
- Table 4 prints the focal length of the third group as -170.0; it is +170.0.
- The same lens turned round is used in the projector to widen the picture again.
- The table was read by an AI from the text of the patent and traced before it was taken.
