# Stereo microscope objective, 5 elements, 78.5 mm, NA 0.3

- lens: US7136229B2/embodiment-2
- source: US7136229B2
- example: Embodiment 2
- type: stereo microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.5
- numerical_aperture: 0.3
- wavelength_um: 0.5461
- reading: AI

## Description

A stereo microscope objective by Carl Zeiss Jena GmbH from the patent "Stereoscopic microscope
objective". It has 5 elements with spherical surfaces only. The focal length is 78.5 mm, the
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 46.993.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.288 | 4 | 1.6164 / 44.2 | element 1, patent surface 10 |
| 2 | -769.5 | 0.85 | air | patent surface 9 |
| 3 | -415.764 | 16 | 1.6203 / 63 | element 2, patent surface 8 |
| 4 | -42.475 | 1.85 | air | patent surface 7 |
| 5 | 105.075 | 13 | 1.4985 / 81.2 | element 3, patent surface 6 |
| 6 | -76.627 | 0.15 | air | patent surface 5 |
| 7 | 73.918 | 12 | 1.4985 / 81.2 | element 4, patent surface 4 |
| 8 | -160.878 | 3.01 | air | patent surface 3 |
| 9 | -87.219 | 4 | 1.6164 / 44.2 | element 5, patent surface 2 |
| 10 | 169.194 | 77.3 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.5 | mm | 0.314 | printed | table or the text next to it |

## Printed but not compared

- Distance of 77.3 after the last surface: the paraxial focus is at 76.339. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
