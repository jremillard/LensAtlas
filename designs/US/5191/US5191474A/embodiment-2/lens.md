# Condenser of a microfilm scanner, stronger in one direction

- lens: US5191474A/embodiment-2
- source: US5191474A
- example: Second embodiment, Table 2, in text.md
- type: other lens
- elements: 3
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The condenser lenses that light a film in a scanner, by Minolta. Only a narrow slit of the film is
read at a time. A lens with a toric face makes the image of the lamp filament wider across the slit,
so more light goes through the projection lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The table runs from the projection lens to the lamp, as printed. Here y is the direction across
  the slit (the sagittal section of the patent) and x the direction along it.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | 1.5168/64.2 |  |
| 2 | sphere | -37 | 1 | air |  |
| 3 | sphere | 40 | 8 | 1.5168/64.2 |  |
| 4 | sphere | infinity | 10 | air |  |
| 5 | toroid | y: 40, x: 16 | 9 | 1.5168/64.2 |  |
| 6 | sphere | infinity | 10.98178 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length across the slit (y) |  | 29.3 | mm | 0.117 | printed | Table 2, text.md |
| f_x | focal length along the slit (x) |  | 22 | mm | 0.088 | printed | Table 2, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 5 along the slit is printed 10.0. That gives a focal length of 17.7 mm there, but 22.0 mm
  is printed. With 16.0 it is 22.04 mm, and the printed magnifications (-1/2.1 and -1/3.3) then
  belong to the same place of the pupil, 76 and 78 mm in front of the lens. With 10.0 they do not.
- The table was read by an AI from the text of the patent and traced before it was taken.
