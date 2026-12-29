# Microscope objective, 9 elements, 10 mm, NA 0.75

- lens: US12174359B2/table-1
- source: US12174359B2
- example: Table 1
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 0.75
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Carl Zeiss CMP GmbH from the patent "Apochromatic microscope objective and
microscope". It has 9 elements with spherical surfaces only. The focal length is 10 mm, the
numerical aperture on the side of the specimen 0.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.67 | 1.01 | 1.6968 / 50.5 | element 1, patent surface 16 |
| 2 | 8.415 | 6.339 | 1.7686 / 26.3 | element 2, patent surface 15 |
| 3 | 13.143 | 7.313 | air | patent surface 14 |
| 4 | -8.913 | 1.787 | 1.7434 / 32.1 | element 3, patent surface 13 |
| 5 | 24.58 | 5.533 | 1.5945 / 68 | element 4, patent surface 12 |
| 6 | -15.645 | 0.298 | air | patent surface 11 |
| 7 | 39.809 | 6.325 | 1.4399 / 94.5 | element 5, patent surface 10 |
| 8 | -18.171 | 0.994 | air | patent surface 9 |
| 9 | 21.91 | 7.462 | 1.4399 / 94.5 | element 6, patent surface 8 |
| 10 | -15.962 | 1.01 | 1.694 / 54.5 | element 7, patent surface 7 |
| 11 | infinity | 0.429 | air | patent surface 6 |
| 12 | 15.732 | 11.629 | 1.4399 / 94.5 | element 8, patent surface 5 |
| 13 | -53.084 | 0.185 | air | patent surface 4 |
| 14 | 9.173 | 8.18 | 1.8882 / 40.5 | element 9, patent surface 3 |
| 15 | 6.492 | 1.485 | air | patent surface 2 |
| 16 | infinity | 0.17 | 1.5256 / 54.3 | patent surface 1, cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
