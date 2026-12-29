# Microscope objective, 6 elements, 6.917 mm, NA 0.65

- lens: US3583789A/table-10
- source: US3583789A
- example: Table 10
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.917
- numerical_aperture: 0.65
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Bausch & Lomb Incorporated from the patent "Multipowered micro-objective
group having common means for aberration correction". It has 6 elements with spherical surfaces
only. The focal length is 6.917 mm, the numerical aperture on the side of the specimen 0.65. The
printed magnification is 8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.9858.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.48 | 4.16 | 1.514 / 70 | element 1, patent surface 10 |
| 2 | -10.96 | 3.12 | 1.749 / 35 | element 2, patent surface 9 |
| 3 | -40.56 | 0.48 | air | patent surface 8 |
| 4 | 20.16 | 3.76 | 1.514 / 70 | element 3, patent surface 7 |
| 5 | -12.24 | 1.52 | 1.72 / 29.3 | element 4, patent surface 6 |
| 6 | -69.2 | 0.48 | air | patent surface 5 |
| 7 | 10.72 | 2.48 | 1.514 / 70 | element 5, patent surface 4 |
| 8 | 78.72 | 0.24 | air | patent surface 3 |
| 9 | 5.36 | 7.2 | 1.62 / 60.3 | element 6, patent surface 2 |
| 10 | 6.32 | 0.56 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.917 | mm | 0.0277 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.56 after the last surface: the paraxial focus is at -0.16178. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 8: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the table in units of D, the distance from specimen to image, which is 80 mm.
  The numbers here are already scaled to mm. Only the front part is given here, because its focal
  length is printed.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
