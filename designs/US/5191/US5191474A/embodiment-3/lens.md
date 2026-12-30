# Condenser of a microfilm scanner, stronger in one direction

- lens: US5191474A/embodiment-3
- source: US5191474A
- example: Third embodiment, Table 3, in text.md
- type: other lens
- elements: 3
- surfaces: sphere, conic, toroid or cylinder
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The table runs from the projection lens to the lamp, as printed. Here y is the direction across
  the slit (the sagittal section of the patent) and x the direction along it.
- The number ε of the patent is 1 + K here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -90, x: -29 | 12 | 1.523/64.2 |  |
| 2 | toroid | y: -29, x: -14 | 1 | air |  |
| 3 | sphere | infinity | 5 | 1.525/64.2 |  |
| 4 | sphere | infinity | 1 | air |  |
| 5 | conic | 20.5 | 20 | 1.523/64.2 | asphere |
| 6 | sphere | infinity | 12.59493 | air |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -0.63 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length across the slit (y) |  | 26.3 | mm | 0.105 | printed | Table 3, text.md |
| f_x | focal length along the slit (x) |  | 19.8 | mm | 0.0792 | printed | Table 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The pupil of the projection lens is not at infinity. The printed magnifications -1/3.2 and -1/4.5
  belong to a pupil about 98 mm in front of the lens; the text prints only its distance from the
  film, 74.5 mm.
- One lens is a plate of heat absorbing glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
