# Oil immersion microscope objective, 13 elements, 1.8277 mm, NA 1.3

- lens: US3746428A/table-2
- source: US3746428A
- example: Table 2
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8277
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

An oil immersion microscope objective by American Optical Corporation from the patent "Oil immersion
type microscope objective". It has 13 elements with spherical surfaces only. The focal length is
1.8277 mm, the numerical aperture on the side of the specimen 1.3. It is an immersion objective. The
printed magnification is 100.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 4.7517.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.935 | 1.955 | 1.78446 / 25.75 | element 1, patent surface 20 |
| 2 | -6.21 | 2.088 | 1.78833 / 50.47 | element 2, patent surface 19 |
| 3 | 8.13 | 9.237 | air | patent surface 18 |
| 4 | 9.492 | 2 | 1.68049 / 37.36 | element 3, patent surface 17 |
| 5 | 7.135 | 3.18 | 1.43381 / 94.93 | element 4, patent surface 16 |
| 6 | -14.55 | 0.026 | air | patent surface 15 |
| 7 | -46.906 | 1 | 1.68049 / 37.36 | element 5, patent surface 14 |
| 8 | 6.356 | 3.031 | 1.43381 / 94.93 | element 6, patent surface 13 |
| 9 | -57.211 | 0.311 | air | patent surface 12 |
| 10 | 11.897 | 3.675 | 1.43381 / 94.93 | element 7, patent surface 11 |
| 11 | -5.01 | 1 | 1.68049 / 37.36 | element 8, patent surface 10 |
| 12 | 735.132 | 0.031 | air | patent surface 9 |
| 13 | 13.178 | 3.561 | 1.43381 / 94.93 | element 9, patent surface 8 |
| 14 | -5.277 | 1 | 1.64316 / 47.95 | element 10, patent surface 7 |
| 15 | -7.25 | 0.3 | air | patent surface 6 |
| 16 | 6.077 | 1.95 | 1.78833 / 50.47 | element 11, patent surface 5 |
| 17 | 11.688 | 0.02 | air | patent surface 4 |
| 18 | 2.606 | 2.944 | 1.80264 / 46.75 | element 12, patent surface 3 |
| 19 | 1.653 | 0.53 | 1.517 / 64.5 | element 13, patent surface 2 |
| 20 | infinity | 0.32 | 1.515 | patent surface 1, oil, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8277 | mm | 0.00731 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.32 after the last surface: the paraxial focus is at 0.30893. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no index for the immersion oil. 1.515 is a usual value.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
