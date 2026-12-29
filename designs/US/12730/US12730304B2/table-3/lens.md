# Microscope objective, 15 elements, 8.225 mm, NA 1

- lens: US12730304B2/table-3
- source: US12730304B2
- example: Table 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.225
- numerical_aperture: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Carl Zeiss Microscopy GmbH from the patent "Infinity-corrected microscope
objective for scanning applications". It has 15 elements with spherical surfaces only. The focal
length is 8.225 mm, the numerical aperture on the side of the specimen 1. The printed magnification
is 20. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 16.45.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.873 | 1 | 1.581 / 40.75 | element 1 |
| 2 | 14.04 | 25 | 1.613 / 44.49 | element 2 |
| 3 | 22.604 | 6.243 | air |  |
| 4 | -42.712 | 6.106 | 1.589 / 61.27 | element 3 |
| 5 | -18.702 | 1.669 | 1.673 / 38.26 | element 4 |
| 6 | -42.806 | 0.631 | air |  |
| 7 | 88.252 | 8.081 | 1.847 / 23.78 | element 5 |
| 8 | -142.575 | 10.312 | air |  |
| 9 | 77.638 | 25 | 1.637 / 42.41 | element 6 |
| 10 | 45.052 | 17.776 | 1.439 / 94.95 | element 7 |
| 11 | -26.083 | 10.845 | 1.713 / 53.83 | element 8 |
| 12 | -37.642 | 4.54 | air |  |
| 13 | 60.618 | 8.938 | 1.439 / 94.95 | element 9 |
| 14 | -46.368 | 2.138 | 1.637 / 42.41 | element 10 |
| 15 | 24.348 | 9.896 | 1.592 / 68.37 | element 11 |
| 16 | -205.611 | 0.544 | air |  |
| 17 | 25.823 | 13.153 | 1.487 / 84.47 | element 12 |
| 18 | 73.714 | 0.664 | air |  |
| 19 | 13.538 | 7.99 | 1.456 / 90.9 | element 13 |
| 20 | 25.889 | 0.1 | air |  |
| 21 | 8.331 | 6.725 | 1.883 / 40.76 | element 14 |
| 22 | 2.084 | 1.957 | 1.459 / 67.82 | element 15 |
| 23 | infinity | 0.302 | 1.333 / 55.8 | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.225 | mm | 0.0823 | printed | printed magnification 20, with a tube lens of f = 164.5 mm, which the patent names |

## Printed but not compared

- Distance of 0.302 after the last surface: the paraxial focus is at 0.38075. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1 gives an RMS wavefront error of 0.121
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent only says that the objectives with up to nine lenses have object heights of more
  than 0.3.
