# Oil immersion microscope objective, 9 elements, 1.8277 mm, NA 1.25

- lens: US3598474A/table-2
- source: US3598474A
- example: Table 2
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8277
- numerical_aperture: 1.25
- wavelength_um: 0.5876
- reading: AI

## Description

An oil immersion microscope objective by American Optical Corporation from the patent
"Oil-immersion-type microscope objective". It has 9 elements with spherical surfaces only. The focal
length is 1.8277 mm, the numerical aperture on the side of the specimen 1.25. It is an immersion
objective. The printed magnification is 100.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.5714.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.807 | 1.807 | 1.61328 / 44.28 | element 1, patent surface 14 |
| 2 | 6.316 | 2.134 | 1.75496 / 27.57 | element 2, patent surface 13 |
| 3 | -57.458 | 15.209 | air | patent surface 12 |
| 4 | 24.331 | 5.073 | 1.48651 / 84.46 | element 3, patent surface 11 |
| 5 | -5.821 | 1.165 | 1.80491 / 25.42 | element 4, patent surface 10 |
| 6 | -25.988 | 0.051 | air | patent surface 9 |
| 7 | 8.142 | 4.678 | 1.48651 / 84.46 | element 5, patent surface 8 |
| 8 | -8.142 | 1.225 | 1.80491 / 25.42 | element 6, patent surface 7 |
| 9 | -15.997 | 0.3 | air | patent surface 6 |
| 10 | 6.179 | 2.044 | 1.78833 / 50.47 | element 7, patent surface 5 |
| 11 | 11.187 | 0.02 | air | patent surface 4 |
| 12 | 2.788 | 2.919 | 1.96028 / 34.92 | element 8, patent surface 3 |
| 13 | 1.6535 | 0.58 | 1.517 / 64.54 | element 9, patent surface 2 |
| 14 | infinity | 0.31 | 1.515 | patent surface 1, oil, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8277 | mm | 0.00731 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.31 | mm | 0.0051 | printed | printed distance to the specimen |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two values are hard to read on the page. Surface 13 is taken as -6.316 and the index of lens 3 as
  1.78833, which give the printed focal length.
- The patent prints no index for the immersion oil. 1.515 is a usual value.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
