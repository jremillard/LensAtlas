# Stereo microscope objective, 5 elements, 78.2 mm, NA 0.3

- lens: US7136229B2/embodiment-1
- source: US7136229B2
- example: Embodiment 1
- type: stereo microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.2
- numerical_aperture: 0.3
- wavelength_um: 0.5461
- reading: AI

## Description

A stereo microscope objective by Carl Zeiss Jena GmbH from the patent "Stereoscopic microscope
objective". It has 5 elements with spherical surfaces only. The focal length is 78.2 mm, the
numerical aperture on the side of the specimen 0.3.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 47.284.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.068 | 4 | 1.5608 / 53.8 | element 1, patent surface 10 |
| 2 | 112.672 | 0.8 | air | patent surface 9 |
| 3 | 127.098 | 17.03 | 1.6225 / 63.2 | element 2, patent surface 8 |
| 4 | -44.344 | 0.48 | air | patent surface 7 |
| 5 | 143.238 | 13.02 | 1.4879 / 84.1 | element 3, patent surface 6 |
| 6 | -74.99 | 0.15 | air | patent surface 5 |
| 7 | 78.302 | 10.86 | 1.4879 / 84.1 | element 4, patent surface 4 |
| 8 | -160.797 | 2.05 | air | patent surface 3 |
| 9 | -95.031 | 4 | 1.7545 / 35.1 | element 5, patent surface 2 |
| 10 | 546.349 | 80 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.2 | mm | 0.313 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 80 | mm | 0.32 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful value** `f` (calculated 78.807): The table itself gives 78.807, 0.78% from the printed
  value. The printed distance to the specimen agrees with the table.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
