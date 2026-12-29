# Microscope objective, 4 elements, 60 mm, NA 0.04167

- lens: US5159492A/table-5
- source: US5159492A
- example: Table 5
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60
- numerical_aperture: 0.04167
- wavelength_um: 0.29806
- reading: AI

## Description

A microscope objective by Dainippon Screen Mfg. Co., Ltd. from the patent "Objective lens system for
use within microscope". It has 4 elements with spherical surfaces only. The focal length is 60 mm,
the numerical aperture on the side of the specimen 0.04167. The printed magnification is 5.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.
- Field: image heights up to 1.06.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.474 | 6 | 1.454404 | element 1, patent surface 8, fluorite |
| 2 | -4.839 | 0.15 | air | patent surface 7 |
| 3 | -4.52 | 0.7 | 1.488346 | element 2, patent surface 6, quartz |
| 4 | 14.427 | 17.62 | air | patent surface 5 |
| 5 | -9.675 | 0.7 | 1.488346 | element 3, patent surface 4, quartz |
| 6 | 3.367 | 4.4 | air | patent surface 3 |
| 7 | 12.957 | 1.05 | 1.454404 | element 4, patent surface 2, fluorite |
| 8 | -5.953 | 14.39407 | air | patent surface 1, to the paraxial focus |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60 | mm | 0.51 | printed | table or the text next to it |

## Printed but not compared

- Magnification 5: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints an image size of 10.6, and the tube lens of 300 mm gives a magnification
  of 5.
