# Microscope objective, 6 elements, 15 mm, NA 0.16667

- lens: US5144475A/table-3
- source: US5144475A
- example: Table 3
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- numerical_aperture: 0.16667
- wavelength_um: 0.29806
- reading: AI

## Description

A microscope objective by Dainippon Screen Mfg. Co., Ltd. from the patent "Objective lens system for
use within microscope". It has 6 elements with spherical surfaces only. The focal length is 15 mm,
the numerical aperture on the side of the specimen 0.16667. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.9987.
- Field: image heights up to 0.27.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.71 | 5.5 | 1.454404 | element 1, patent surface 12, fluorite |
| 2 | -10.7 | 1.35 | air | patent surface 11 |
| 3 | -7 | 4.05 | 1.488346 | element 2, patent surface 10, quartz |
| 4 | 4.03 | 0.1 | air | patent surface 9 |
| 5 | 3.616 | 3.95 | 1.454404 | element 3, patent surface 8, fluorite |
| 6 | -3.785 | 0.1 | air | patent surface 7 |
| 7 | -3.422 | 5 | 1.488346 | element 4, patent surface 6, quartz |
| 8 | -6.9 | 0.1 | air | patent surface 5 |
| 9 | 6.412 | 5 | 1.454404 | element 5, patent surface 4, fluorite |
| 10 | -6.07 | 0.1 | air | patent surface 3 |
| 11 | -3.422 | 0.9 | 1.488346 | element 6, patent surface 2, quartz |
| 12 | 5.35 | 2.02703 | air | patent surface 1, to the paraxial focus |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.51 | printed | table or the text next to it |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints an image size of 10.8, and the tube lens of 300 mm gives a magnification
  of 20.
