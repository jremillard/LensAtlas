# Microscope objective, 5 elements, 10.51 mm, NA 0.4

- lens: US3592530A/table-3
- source: US3592530A
- example: Table 3
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.51
- numerical_aperture: 0.4
- wavelength_um: 0.5461
- reading: AI

## Description

A microscope objective by Ernst Leitz G.m.b.H. from the patent "Anastigmatic medium-power microscope
objective providing a flattened image field". It has 5 elements with spherical surfaces only. The
focal length is 10.51 mm, the numerical aperture on the side of the specimen 0.4. The printed
magnification is 16.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4077.
- Field: not given.
- Specimen: at the last surface, the front of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.938 | 1.1 | 1.7343 / 28.1 | element 1, patent surface 11 |
| 2 | -18.026 | 1 | air | patent surface 10 |
| 3 | 29.232 | 2 | 1.56606 / 60.5 | element 2, patent surface 9 |
| 4 | -29.232 | 30.25 | air | patent surface 8 |
| 5 | 9.84 | 2 | 1.60973 / 59.2 | element 3, patent surface 7 |
| 6 | -9.84 | 1 | 1.7686 / 26.3 | element 4, patent surface 6 |
| 7 | infinity | 0.4 | air | patent surface 5 |
| 8 | 4.982 | 7 | 1.61022 / 49 | element 5, patent surface 4 |
| 9 | 3.16 | 0.794 | air | patent surface 3 |
| 10 | infinity | 0.17 | 1.52491 / 58.3 | patent surface 2 |
| 11 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.51 | mm | 0.042 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0 after the last surface: the paraxial focus is at -0.64887. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 16.2: not a property of the lens alone, because it depends on the tube length or
  tube lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
