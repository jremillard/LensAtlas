# Microscope objective, 10 elements, 9.75 mm, NA 0.8

- lens: US12174359B2/table-3
- source: US12174359B2
- example: Table 3
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.75
- numerical_aperture: 0.8
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Carl Zeiss CMP GmbH from the patent "Apochromatic microscope objective and
microscope". It has 10 elements with spherical surfaces only. The focal length is 9.75 mm, the
numerical aperture on the side of the specimen 0.8.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.6.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.357 | 1 | 1.737 / 51.2 | element 1, patent surface 18 |
| 2 | 8.641 | 4.5 | 1.795 / 28.2 | element 2, patent surface 17 |
| 3 | 12.46 | 8.5 | air | patent surface 16 |
| 4 | -8.616 | 1.1 | 1.658 / 39.5 | element 3, patent surface 15 |
| 5 | 86.078 | 5.565 | 1.487 / 84.1 | element 4, patent surface 14 |
| 6 | -13.7545 | 0.15 | air | patent surface 13 |
| 7 | 71.215 | 6.46 | 1.439 / 94.5 | element 5, patent surface 12 |
| 8 | -18.24 | 0.15 | air | patent surface 11 |
| 9 | 24.881 | 8.079 | 1.435 / 94.8 | element 6, patent surface 10 |
| 10 | -17.904 | 1 | 1.792 / 47.2 | element 7, patent surface 9 |
| 11 | 94.176 | 4.623 | 1.435 / 94.8 | element 8, patent surface 8 |
| 12 | -25.682 | 0.2 | air | patent surface 7 |
| 13 | 14.747 | 11.636 | 1.46 / 89.5 | element 9, patent surface 6 |
| 14 | 152.41 | 0.2 | air | patent surface 5 |
| 15 | 9.164 | 8.2 | 1.839 / 42.5 | element 10, patent surface 4 |
| 16 | 6.281 | 1.526 | air | patent surface 3 |
| 17 | infinity | 0.17 | 1.525 / 54.3 | patent surface 2 |
| 18 | infinity | 0.01971 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.75 | mm | 0.039 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
