# Microscope objective, 7 elements, 4.53 mm, NA 0.65

- lens: US3592530A/table-9
- source: US3592530A
- example: Table 9
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- numerical_aperture: 0.65
- wavelength_um: 0.5461
- reading: AI

## Description

A microscope objective by Ernst Leitz G.m.b.H. from the patent "Anastigmatic medium-power microscope
objective providing a flattened image field". It has 7 elements with spherical surfaces only. The
focal length is 4.53 mm, the numerical aperture on the side of the specimen 0.65. The printed
magnification is 39.67.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.8869.
- Field: not given.
- Specimen: at the last surface, the front of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.47 | 1.2 | 1.62985 / 38.8 | element 1, patent surface 14 |
| 2 | -16.759 | 0.3 | air | patent surface 13 |
| 3 | infinity | 1.5 | 1.72311 / 29.3 | element 2, patent surface 12 |
| 4 | -40.328 | 30.35 | air | patent surface 11 |
| 5 | 9.5 | 2 | 1.57086 / 63 | element 3, patent surface 10 |
| 6 | -7.924 | 0.9 | 1.79192 / 25.5 | element 4, patent surface 9 |
| 7 | infinity | 1.5 | air | patent surface 8 |
| 8 | 5.081 | 2.12 | 1.5201 / 65 | element 5, patent surface 7 |
| 9 | -18.793 | 0.8 | 1.79192 / 25.5 | element 6, patent surface 6 |
| 10 | 51.111 | 0.3 | air | patent surface 5 |
| 11 | 2.922 | 3.56 | 1.72311 / 29.3 | element 7, patent surface 4 |
| 12 | 2.45 | 0.312 | air | patent surface 3 |
| 13 | infinity | 0.17 | 1.52491 / 58.3 | patent surface 2 |
| 14 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.51 | printed | printed distance to the specimen |

## Printed but not compared

- Magnification 39.67: not a property of the lens alone, because it depends on the tube length or
  tube lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
