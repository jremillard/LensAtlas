# Microscope objective, 6 elements, 18.267 mm, NA 0.3

- lens: US4326779A/table-ii
- source: US4326779A
- example: Table II
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.267
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "10.times. Microscope
objective". It has 6 elements with spherical surfaces only. The focal length is 18.267 mm, the
numerical aperture on the side of the specimen 0.3.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.96.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.01 | 3 | 1.564 / 60.8 | element 1, patent surface 10 |
| 2 | -93.591 | 0.5 | air | patent surface 9 |
| 3 | 16.612 | 4 | 1.434 / 95.58 | element 2, patent surface 8 |
| 4 | -36.968 | 1.5 | 1.613 / 44.29 | element 3, patent surface 7 |
| 5 | 10.41 | 4 | 1.434 / 95.58 | element 4, patent surface 6 |
| 6 | 24.89 | 17.12 | air | patent surface 5 |
| 7 | 15.91 | 2.9 | 1.434 / 95.58 | element 5, patent surface 4 |
| 8 | -18.28 | 0.57 | air | patent surface 3 |
| 9 | 5.743 | 5 | 1.782 / 37.08 | element 6, patent surface 2 |
| 10 | 2.835 | 1.20194 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.267 | mm | 0.0731 | printed | text before the table: "where f is 18.267" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
