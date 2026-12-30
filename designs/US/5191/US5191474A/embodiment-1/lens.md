# Condenser of a microfilm scanner, stronger in one direction

- lens: US5191474A/embodiment-1
- source: US5191474A
- example: First embodiment, Table 1, in text.md
- type: other lens
- elements: 4
- surfaces: sphere, conic, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The condenser lenses that light a film in a scanner, by Minolta. Only a narrow slit of the film is
read at a time. A cylinder lens in front of the lamp makes the image of the lamp filament wider
across the slit, so more light goes through the projection lens.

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

- Object at a distance of 90.09 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 7 | 1.523/58.1 |  |
| 2 | sphere | -60 | 1 | air |  |
| 3 | sphere | 60 | 7 | 1.527/69 |  |
| 4 | sphere | infinity | 1 | air |  |
| 5 | conic | 20.5 | 20 | 1.523/58.1 | asphere |
| 6 | sphere | infinity | 1 | air |  |
| 7 | toroid | y: 15.6, x: infinity | 6 | 1.517/64.2 |  |
| 8 | sphere | infinity | 13 | air |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -0.63 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length across the slit (y) |  | 19.6 | mm | 0.0784 | printed | Table 1, text.md |
| f_x | focal length along the slit (x) |  | 24.85 | mm | 0.0994 | printed | Table 1, text.md |
| magnification | magnification across the slit (y) |  | -0.21725 |  | 0.002 | printed | Table 1, text.md: β1 = -1/4.603 |
| magnification_x | magnification along the slit (x) |  | -0.33535 |  | 0.003 | printed | Table 1, text.md: β2 = -1/2.982 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the pupil of the projection lens: 72.09 mm (S) and 18 mm (A) in front of surface 1.
  With this distance both printed magnifications come out. The image is the filament of the lamp, 13
  mm (B) behind the last surface. Across the slit its image lies 6 mm nearer.
- The conic makes the lamp image sharper: K = -0.63 leaves an error of 1.7 wavelengths where ε taken
  as K would leave 11.
- One lens is a plate of heat absorbing glass with one curved face.
- The table was read by an AI from the text of the patent and traced before it was taken.
