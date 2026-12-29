# Microscope objective, 3 elements, 30 mm, NA 0.083

- lens: US5121255A/example-2
- source: US5121255A
- example: Example 2
- type: microscope objective
- elements: 3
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
microscope". It has 3 elements with spherical surfaces only. The focal length is 30 mm, the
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
| 1 | 10.06 | 3.8 | 1.454404 | element 1, patent surface 6, fluorite |
| 2 | -5.613 | 0.16 | air | patent surface 5 |
| 3 | -5.4 | 3.75 | 1.488346 | element 2, patent surface 4, quartz |
| 4 | 44.71 | 21.4 | air | patent surface 3 |
| 5 | 13.83 | 1 | 1.488346 | element 3, patent surface 2, quartz |
| 6 | 44.3 | 2.95555 | air | patent surface 1, to the paraxial focus |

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

- Radius R6 is printed as +10.060. The text calls the lens biconvex, and only -10.060 gives the
  printed power, so the sign is changed.
- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Field: the patent prints an image size of 10.6 and a magnification of 10.
