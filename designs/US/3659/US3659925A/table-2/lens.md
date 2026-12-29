# Microscope objective, 5 elements, 72.986 mm, NA 0.07

- lens: US3659925A/table-2
- source: US3659925A
- example: Table 2
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.986
- numerical_aperture: 0.07
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by American Optical Corporation from the patent "Three component 2.5x
microscope objective". It has 5 elements with spherical surfaces only. The focal length is 72.986
mm, the numerical aperture on the side of the specimen 0.07. The printed magnification is 2.5.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.22.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5 | 3.463 | 1.69669 / 56.13 | element 1, patent surface 8 |
| 2 | -15.5 | 1.5 | 1.74054 / 27.59 | element 2, patent surface 7 |
| 3 | 100.16 | 14.47 | air | patent surface 6 |
| 4 | -9.886 | 1.09 | 1.64316 / 47.92 | element 3, patent surface 5 |
| 5 | 4.843 | 2.326 | 1.71715 / 29.51 | element 4, patent surface 4 |
| 6 | -19.61 | 5.84 | air | patent surface 3 |
| 7 | -6.1617 | 1.5 | 1.69669 / 56.13 | element 5, patent surface 2 |
| 8 | infinity | 9.48 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.986 | mm | 0.292 | printed | table or the text next to it |

## Printed but not compared

- Distance of 9.48 after the last surface: the paraxial focus is at 9.5954. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 2.5: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
