# Microscope objective, 10 elements, 4.2 mm, NA 0.85

- lens: US3572902A/table
- source: US3572902A
- example: The table of the patent
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- numerical_aperture: 0.85
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "High magnification achromatic
microscope objective having a wide, flat field". It has 10 elements with spherical surfaces only.
The focal length is 4.2 mm, the numerical aperture on the side of the specimen 0.85. The printed
magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.1374.
- Field: not given.
- Specimen: at the last surface, the front of the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.7 | 1 | 1.487 / 70 | element 1, patent surface 18 |
| 2 | 7.84 | 3 | 1.434 / 95.2 | element 2, patent surface 17 |
| 3 | -6.49 | 1 | 1.617 / 67.7 | element 3, patent surface 16 |
| 4 | 224 | 0.2 | air | patent surface 15 |
| 5 | 15.5 | 1.5 | 1.434 / 95.2 | element 4, patent surface 14 |
| 6 | 111 | 13 | air | patent surface 13 |
| 7 | -43.6 | 2.2 | 1.434 / 95.2 | element 5, patent surface 12 |
| 8 | -4.99 | 0.8 | 1.613 / 43.9 | element 6, patent surface 11 |
| 9 | -12.6 | 0.1 | air | patent surface 10 |
| 10 | 7.71 | 1.6 | 1.434 / 95.2 | element 7, patent surface 9 |
| 11 | -29.5 | 0.19 | air | patent surface 8 |
| 12 | 3.88 | 2.1 | 1.434 / 95.2 | element 8, patent surface 7 |
| 13 | -47.6 | 0.4 | 1.613 / 43.9 | element 9, patent surface 6 |
| 14 | 14.4 | 0.05 | air | patent surface 5 |
| 15 | 2.21 | 2.8 | 1.486 / 81.5 | element 10, patent surface 4 |
| 16 | 1.26 | 0.209 | air | patent surface 3 |
| 17 | infinity | 0.17 | 1.5229 / 59.9 | patent surface 2 |
| 18 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.0168 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.51 | printed | printed distance to the specimen |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent only gives a field number of about 30, without the magnification of this table.
