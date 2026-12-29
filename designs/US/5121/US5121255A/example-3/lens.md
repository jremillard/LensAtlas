# Microscope objective, 4 elements, 30 mm, NA 0.083

- lens: US5121255A/example-3
- source: US5121255A
- example: Example 3
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- numerical_aperture: 0.083
- wavelength_um: 0.29806
- reading: AI

## Description

A microscope objective by Dainippon Screen Mfg. Co. from the patent "Objective lens system for
microscope". It has 4 elements with spherical surfaces only. The focal length is 30 mm, the
numerical aperture on the side of the specimen 0.083. The printed magnification is 10.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.9797.
- Field: image heights up to 0.53.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.6 | 3.6 | 1.454404 | element 1, patent surface 8, fluorite |
| 2 | -5.7 | 0.2 | air | patent surface 7 |
| 3 | -5.3 | 0.9 | 1.488346 | element 2, patent surface 6, quartz |
| 4 | 17.55 | 20.5 | air | patent surface 5 |
| 5 | 7.26 | 1 | 1.488346 | element 3, patent surface 4, quartz |
| 6 | -22.8 | 0.1 | air | patent surface 3 |
| 7 | -5.2 | 3.5 | 1.488346 | element 4, patent surface 2, quartz |
| 8 | -17.43 | 2.58564 | air | patent surface 1, to the paraxial focus |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.51 | printed | table or the text next to it |

## Printed but not compared

- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent prints an image size of 10.6 and a magnification of 10.
