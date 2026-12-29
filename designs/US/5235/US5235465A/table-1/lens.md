# Microscope objective, 11 elements, 6 mm, NA 0.41667

- lens: US5235465A/table-1
- source: US5235465A
- example: Table 1
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- numerical_aperture: 0.41667
- wavelength_um: 0.29806
- reading: AI

## Description

A microscope objective by Dainippon Screen Mfg. Co., Ltd. from the patent "Objective lens system for
use within microscope". It has 11 elements with spherical surfaces only. The focal length is 6 mm,
the numerical aperture on the side of the specimen 0.41667. The printed magnification is 50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 298.06 nm.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.9968.
- Field: image heights up to 0.106.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.9307 | 10 | 1.488346 | element 1, patent surface 22, quartz |
| 2 | -9.8859 | 0.05 | air | patent surface 21 |
| 3 | 14.527 | 1.619 | 1.454404 | element 2, patent surface 20, fluorite |
| 4 | -1338.191 | 14.245 | air | patent surface 19 |
| 5 | -97.5948 | 0.9 | 1.488346 | element 3, patent surface 18, quartz |
| 6 | 5.0839 | 0.05 | air | patent surface 17 |
| 7 | 4.5562 | 3 | 1.454404 | element 4, patent surface 16, fluorite |
| 8 | -6.0915 | 0.186 | air | patent surface 15 |
| 9 | -5.1468 | 0.9 | 1.488346 | element 5, patent surface 14, quartz |
| 10 | 5.0603 | 0.05 | air | patent surface 13 |
| 11 | 4.7863 | 2.575 | 1.454404 | element 6, patent surface 12, fluorite |
| 12 | -8.74 | 0.05 | air | patent surface 11 |
| 13 | 7.5628 | 1.914 | 1.454404 | element 7, patent surface 10, fluorite |
| 14 | -6.6882 | 0.05 | air | patent surface 9 |
| 15 | -6.2226 | 0.9 | 1.488346 | element 8, patent surface 8, quartz |
| 16 | 2.5485 | 0.442 | air | patent surface 7 |
| 17 | 2.816 | 2.16 | 1.454404 | element 9, patent surface 6, fluorite |
| 18 | -3.8063 | 0.081 | air | patent surface 5 |
| 19 | -3.3092 | 3.405 | 1.488346 | element 10, patent surface 4, quartz |
| 20 | -5.051 | 0.05 | air | patent surface 3 |
| 21 | 1.5032 | 1.874 | 1.488346 | element 11, patent surface 2, quartz |
| 22 | 0.4995 | 0.49937 | air | patent surface 1, to the paraxial focus |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Magnification 50: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints an image size of 10.6, and the tube lens of 300 mm gives a magnification
  of 50.
