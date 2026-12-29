# Microscope objective, 10 elements, 4.563 mm, NA 0.8

- lens: US4379623A/table-ii
- source: US4379623A
- example: Table II
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.563
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Warner Lambert Technologies, Inc. from the patent "40x Microscope
objective". It has 10 elements with spherical surfaces only. The focal length is 4.563 mm, the
numerical aperture on the side of the specimen 0.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 7.3008.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.5 | 1.3 | 1.523 / 51.48 | element 1, patent surface 15 |
| 2 | 7.599 | 2 | 1.785 / 25.75 | element 2, patent surface 14 |
| 3 | 8.388 | 3.9 | air | patent surface 13 |
| 4 | 10.9 | 1.3 | 1.699 / 30.06 | element 3, patent surface 12 |
| 5 | 6.707 | 4 | 1.487 / 84.46 | element 4, patent surface 11 |
| 6 | -5.603 | 1.3 | 1.517 / 64.16 | element 5, patent surface 10 |
| 7 | -56.403 | 5.9 | air | patent surface 9 |
| 8 | 9.015 | 3.4 | 1.487 / 84.46 | element 6, patent surface 8 |
| 9 | -6.538 | 1.3 | 1.517 / 64.16 | element 7, patent surface 7 |
| 10 | infinity | 0.57 | air | patent surface 6 |
| 11 | 4.8 | 3.3 | 1.487 / 84.46 | element 8, patent surface 5 |
| 12 | -12.936 | 1.2 | 1.523 / 51.48 | element 9, patent surface 4 |
| 13 | 12.57 | 0.182 | air | patent surface 3 |
| 14 | 2.518 | 2.3 | 1.786 / 50.22 | element 10, patent surface 2 |
| 15 | 2.157 | 0.41048 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.563 | mm | 0.0183 | printed | text before the table: "where f is 4.563 mm" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
