# Microscope objective, 5 elements, 16.517 mm, NA 0.09

- lens: US3583789A/table-8
- source: US3583789A
- example: Table 8
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.517
- numerical_aperture: 0.09
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Bausch & Lomb Incorporated from the patent "Multipowered micro-objective
group having common means for aberration correction". It has 5 elements with spherical surfaces
only. The focal length is 16.517 mm, the numerical aperture on the side of the specimen 0.09. The
printed magnification is 0.8.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.964.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.12 | 2.48 | 1.514 / 70 | element 1, patent surface 9 |
| 2 | -18.72 | 0.4 | air | patent surface 8 |
| 3 | 15.84 | 1.84 | 1.751 / 27.8 | element 2, patent surface 7 |
| 4 | 7.44 | 3.04 | 1.514 / 70 | element 3, patent surface 6 |
| 5 | 80.16 | 23.84 | air | patent surface 5 |
| 6 | 31.92 | 2.48 | 1.72 / 29.3 | element 4, patent surface 4 |
| 7 | -12.72 | 0.02 | air | patent surface 3 |
| 8 | -12 | 1.52 | 1.62 / 60.3 | element 5, patent surface 2 |
| 9 | 17.04 | 10.16 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.517 | mm | 0.0661 | printed | table or the text next to it |

## Printed but not compared

- Distance of 10.16 after the last surface: the paraxial focus is at -9.9386. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 0.8: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the table in units of D, the distance from specimen to image, which is 80 mm.
  The numbers here are already scaled to mm. Only the front part is given here, because its focal
  length is printed.
- Radius R4 is printed as -0.339 D. Table VII of the patent and the printed focal length ask for
  -0.399 D, so 0.399 is used.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
