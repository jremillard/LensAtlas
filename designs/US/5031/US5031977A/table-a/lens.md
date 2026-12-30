# Stepper lens for deep ultraviolet light with one mirror, NA 0.35, 1 times

- lens: US5031977A/table-a
- source: US5031977A
- example: Table A, in text.md
- type: lithography projection lens
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.35
- wavelength_um: 0.2498
- reading: AI

## Description

A lens for a wafer stepper by General Signal, a later form of the Wynne-Dyson lens. The light of the
mask goes through a block of calcium fluoride, a lithium fluoride lens and a thick lens of fused
silica to a concave mirror and comes back the same way to the wafer. So the picture has the size of
the mask, and most errors of the way there cancel on the way back. The three materials let deep
ultraviolet light through and bring two colors to the same place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 249.8 nm, the first of the two printed wavelengths. At 243.8 nm the printed
  indexes are 1.469651 (calcium fluoride), 1.420624 (lithium fluoride) and 1.510984 (fused silica).

## System

- Object at a distance of 1.518 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.35.
- Field: object heights up to 24.3.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 36.75 | 1.467369 | block of calcium fluoride (prism) |
| 2 | sphere | infinity | 13.72 | 1.418866 | lithium fluoride, on the block |
| 3 | sphere | -56.047 | 74.524 | 1.507555 | fused silica, cemented |
| 4 | sphere | -124.368 | 380.874 | air |  |
| 5 | sphere | -508 | -380.874 | mirror | stop, mirror |
| 6 | sphere | -124.368 | -74.524 | 1.507555 | second pass |
| 7 | sphere | -56.047 | -13.72 | 1.418866 | second pass |
| 8 | sphere | infinity | -36.75 | 1.467369 | second pass |
| 9 | sphere | infinity | -1.518 | air | second pass |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | symmetrical system, object and image in one plane |
| image | image distance from the last surface |  | -1.518 | mm | 0.03 | printed | table A, surface 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the way from the object to the mirror once. Here the way back is added, because
  the light passes all lenses twice.
- The table prints the radii without signs. The text says where the centers of the curves lie: 4.059
  mm to the left of the object plane, 2.144 mm to the right of it and 0.614 mm to the left. The
  table gives the same three numbers if all radii are negative here. So thicknesses, radii and signs
  are proven.
- Thickness 5 is printed as "38O.874", with the letter O.
- Object and image lie in the same plane, side by side. The two prisms that part them are drawn here
  as one plane block, as in the table.
- Stop: not marked. The mirror is the plane of symmetry.
- The table was read by an AI from the text of the patent and traced before it was taken.
