# Microscope objective, 6 elements, 6.99 mm, NA 0.5

- lens: US3592530A/table-6
- source: US3592530A
- example: Table 6
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.99
- numerical_aperture: 0.5
- wavelength_um: 0.5461
- reading: AI

## Description

A microscope objective by Ernst Leitz G.m.b.H. from the patent "Anastigmatic medium-power microscope
objective providing a flattened image field". It has 6 elements with spherical surfaces only. The
focal length is 6.99 mm, the numerical aperture on the side of the specimen 0.5. The printed
magnification is 24.84.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.9875.
- Field: not given.
- Specimen: at the last surface, the front of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.32 | 1.2 | 1.67764 / 32 | element 1, patent surface 13 |
| 2 | -17.6 | 0.3 | air | patent surface 12 |
| 3 | infinity | 1.5 | 1.57486 / 57.3 | element 2, patent surface 11 |
| 4 | -23.392 | 30.3 | air | patent surface 10 |
| 5 | 10.55 | 2.2 | 1.57086 / 63 | element 3, patent surface 9 |
| 6 | -10.55 | 0.9 | 1.79192 / 25.5 | element 4, patent surface 8 |
| 7 | 211.88 | 0.2 | air | patent surface 7 |
| 8 | 7.877 | 1.65 | 1.57125 / 55.8 | element 5, patent surface 6 |
| 9 | 43.29 | 0.3 | air | patent surface 5 |
| 10 | 5.05 | 6 | 1.57125 / 55.8 | element 6, patent surface 4 |
| 11 | 3.03 | 0.594 | air | patent surface 3 |
| 12 | infinity | 0.17 | 1.52491 / 58.3 | patent surface 2 |
| 13 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.99 | mm | 0.028 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.51 | printed | printed distance to the specimen |

## Printed but not compared

- Magnification 24.84: not a property of the lens alone, because it depends on the tube length or
  tube lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
