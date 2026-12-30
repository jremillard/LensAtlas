# Lens that projects a flat mask onto a strongly curved surface, 1/5 size

- lens: US5347398A/example
- source: US5347398A
- example: The example in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.431
- magnification: -0.2
- wavelength_um: 0.5876
- reading: AI

## Description

Seven lenses by Essilor that image a flat mask onto a ball-shaped surface with a radius of only 9
mm. It is made to shape artificial eye lenses with ultraviolet light: the mask decides how much
light each place of the plastic lens gets. The last glass is a half ball, and the picture lies on
its round rear face.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at the d line, as printed.

## System

- Object at a distance of 75 from surface 1.
- Stop: 2.4 behind surface 6, the middle of the space.
- Aperture: not given in the text. Beam diameter at surface 1 of 10 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.98 | 3.2 | 1.5168 / 64.2 |  |
| 2 | -27.53 | 0.16 | air |  |
| 3 | 21.43 | 3.2 | 1.5168 / 64.2 |  |
| 4 | -49.38 | 0.8 | air |  |
| 5 | -17.38 | 1.6 | 1.6727 / 32.2 |  |
| 6 | -53.82 | 4.8 | air |  |
| 7 | 45 | 1.6 | 1.6727 / 32.2 |  |
| 8 | 23.15 | 0.8 | air |  |
| 9 | 28.5 | 3.2 | 1.5168 / 64.2 |  |
| 10 | -28.5 | 0.16 | air |  |
| 11 | 24.06 | 3.2 | 1.5168 / 64.2 |  |
| 12 | -24.06 | 2.7 | air |  |
| 13 | infinity | 9 | 1.5168 / 64.2 |  |
| 14 | -9.01 | 0 | air |  |
| 15 | -9.01 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.2 | 1 | 0.006 | printed | text.md |
| f | focal length (object at infinity) |  | 18.431 | mm | 0.02 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: between surfaces 6 and 7. The text does not say where; the middle is a choice for drawings.
- The object distance is "in the order of 75 mm". With 75 mm the image is 0.17 mm behind surface 14
  and the magnification -0.203; with 79 mm it lies on surface 14.
- Surface 15 is the curved image. It coincides with surface 14.
- The table is for the d line, but the text says that the lens is used at 365 to 400 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
