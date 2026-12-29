# Microscope objective, 20 elements, 2 mm, NA 1.25

- lens: US7324274B2/table-2
- source: US7324274B2
- example: Table 2
- type: microscope objective
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 1.25
- wavelength_um: 0.248
- reading: AI

## Description

A microscope objective by Nikon Corporation from the patent "Microscope and immersion objective
lens". It has 20 elements with spherical surfaces only. The focal length is 2 mm, the numerical
aperture on the side of the specimen 1.25. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.9614.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.809 | 1.5 | 1.508551 | element 1, patent surface 40, quartz |
| 2 | -7.995 | 7.74 | air | patent surface 39 |
| 3 | -141.266 | 0.75 | 1.468033 | element 2, patent surface 38, fluorite |
| 4 | 8.332 | 12.49 | air | patent surface 37 |
| 5 | -14.64 | 3.9 | 1.508551 | element 3, patent surface 36, quartz |
| 6 | -14.662 | 7.1 | air | patent surface 35 |
| 7 | 23.499 | 2.8 | 1.468033 | element 4, patent surface 34, fluorite |
| 8 | -14.659 | 0.56 | air | patent surface 33 |
| 9 | -11.095 | 0.75 | 1.508551 | element 5, patent surface 32, quartz |
| 10 | 49.216 | 0.1 | air | patent surface 31 |
| 11 | 15.219 | 3.2 | 1.468033 | element 6, patent surface 30, fluorite |
| 12 | -18.558 | 0.35 | air | patent surface 29 |
| 13 | -14.461 | 0.73 | 1.508551 | element 7, patent surface 28, quartz |
| 14 | 20.705 | 0.15 | air | patent surface 27 |
| 15 | 15.219 | 3.2 | 1.468033 | element 8, patent surface 26, fluorite |
| 16 | -18.558 | 0.35 | air | patent surface 25 |
| 17 | -14.461 | 0.73 | 1.508551 | element 9, patent surface 24, quartz |
| 18 | 20.705 | 0.15 | air | patent surface 23 |
| 19 | 15.182 | 3.2 | 1.468033 | element 10, patent surface 22, fluorite |
| 20 | -18.766 | 0.35 | air | patent surface 21 |
| 21 | -14.397 | 0.73 | 1.508551 | element 11, patent surface 20, quartz |
| 22 | 21.523 | 0.2 | air | patent surface 19 |
| 23 | 14.565 | 4 | 1.468033 | element 12, patent surface 18, fluorite |
| 24 | -14.01 | 0.17 | air | patent surface 17 |
| 25 | -16.675 | 0.7 | 1.508551 | element 13, patent surface 16, quartz |
| 26 | 11.617 | 0.75 | air | patent surface 15 |
| 27 | 16.391 | 2.6 | 1.468033 | element 14, patent surface 14, fluorite |
| 28 | -27.14 | 0.2 | air | patent surface 13 |
| 29 | 8.642 | 3.8 | 1.468033 | element 15, patent surface 12, fluorite |
| 30 | -27.665 | 0.7 | air | patent surface 11 |
| 31 | -15.983 | 0.65 | 1.508551 | element 16, patent surface 10, quartz |
| 32 | 16.822 | 0.07 | air | patent surface 9 |
| 33 | 11.872 | 2.25 | 1.468033 | element 17, patent surface 8, fluorite |
| 34 | -52.321 | 0.13 | air | patent surface 7 |
| 35 | 5.616 | 2 | 1.468033 | element 18, patent surface 6, fluorite |
| 36 | 9.734 | 0.12 | air | patent surface 5 |
| 37 | 2.826 | 1.5 | 1.468033 | element 19, patent surface 4, fluorite |
| 38 | 3.257 | 0.12 | air | patent surface 3 |
| 39 | 1.355 | 1.6 | 1.508551 | element 20, patent surface 2, quartz |
| 40 | 8 | 0.22 | 1.3788 | patent surface 1, water, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.51 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.22 | mm | 0.0051 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no index for the water at 248 nm. 1.3788 is used.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
