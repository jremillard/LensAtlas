# Microscope objective, 24 elements, 4.02 mm, NA 0.55

- lens: US6392814B1/embodiment-1
- source: US6392814B1
- example: Embodiment 1
- type: microscope objective
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- numerical_aperture: 0.55
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objectives lens". It has 24
elements with spherical surfaces only. The focal length is 4.02 mm, the numerical aperture on the
side of the specimen 0.55. The printed magnification is 50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 248 nm.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.421.
- Field: image heights up to 0.15.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.1701 | 2 | 1.508569 | element 1, patent surface 35, Quartz |
| 2 | -4.5665 | 1.3 | 1.468016 | element 2, patent surface 34, Fluorite |
| 3 | 5.6201 | 2.5 | air | patent surface 33 |
| 4 | -6.0366 | 1.3 | 1.468016 | element 3, patent surface 32, Fluorite |
| 5 | 25.3738 | 3.1 | 1.508569 | element 4, patent surface 31, Quartz |
| 6 | -8.1297 | 0.3 | air | patent surface 30 |
| 7 | 11.8642 | 3.2 | 1.508569 | element 5, patent surface 29, Quartz |
| 8 | -11.1236 | 1.9 | 1.468016 | element 6, patent surface 28, Fluorite |
| 9 | 38.8726 | 11.5 | air | patent surface 27 |
| 10 | -8.3953 | 1.35 | 1.508569 | element 7, patent surface 26, Quartz |
| 11 | 301.0727 | 3.2 | 1.468016 | element 8, patent surface 25, Fluorite |
| 12 | -9.2155 | 0.11 | air | patent surface 24 |
| 13 | 45.5926 | 1.3 | 1.508569 | element 9, patent surface 23, Quartz |
| 14 | 11.2815 | 4.5 | 1.474122 | element 10, patent surface 22, SrF2 |
| 15 | -10.8989 | 1.3 | 1.508569 | element 11, patent surface 21, Quartz |
| 16 | 13.8401 | 1.5 | air | patent surface 20 |
| 17 | 26.2162 | 4.5 | 1.468016 | element 12, patent surface 19, Fluorite |
| 18 | -7.7813 | 1.3 | 1.508569 | element 13, patent surface 18, Quartz |
| 19 | 14.8275 | 1.1 | air | patent surface 17 |
| 20 | 17.1234 | 5.25 | 1.468016 | element 14, patent surface 16, Fluorite |
| 21 | -9.8383 | 1.3 | 1.508569 | element 15, patent surface 15, Quartz |
| 22 | 13.7278 | 4.5 | 1.468016 | element 16, patent surface 14, Fluorite |
| 23 | -64.334 | 0.1 | air | patent surface 13 |
| 24 | 28.3871 | 4.55 | 1.468016 | element 17, patent surface 12, Fluorite |
| 25 | -17.6252 | 1.35 | 1.519923 | element 18, patent surface 11, BaF2 |
| 26 | 15.483 | 4.9 | 1.468016 | element 19, patent surface 10, Fluorite |
| 27 | -50.5372 | 0.15 | air | patent surface 9 |
| 28 | 24.736 | 4.5 | 1.468016 | element 20, patent surface 8, Fluorite |
| 29 | -15.6025 | 1.3 | 1.508569 | element 21, patent surface 7, Quartz |
| 30 | -47.9329 | 0.15 | air | patent surface 6 |
| 31 | 20.8995 | 3.1 | 1.468016 | element 22, patent surface 5, Fluorite |
| 32 | 46.04 | 0.1 | air | patent surface 4 |
| 33 | 9.2053 | 4.1 | 1.468016 | element 23, patent surface 3, Fluorite |
| 34 | 127.5017 | 1.3 | 1.508569 | element 24, patent surface 2, Quartz |
| 35 | 24.4298 | 7.485 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.0161 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 7.485 | mm | 0.0299 | printed | printed distance to the specimen |

## Printed but not compared

- Magnification 50: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the plots of the patent are labelled up to an image height of 7.5, at a magnification of
  50, and the light is traced backwards here.
