# Microscope objective, 6 elements, 4.58 mm, NA 0.66

- lens: US3902791A/table-ii
- source: US3902791A
- example: Table II
- type: microscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.58
- numerical_aperture: 0.66
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "40.times. Microscope
objective". It has 6 elements with spherical surfaces only. The focal length is 4.58 mm, the
numerical aperture on the side of the specimen 0.66.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.0456.
- Field: image heights up to 0.3.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.51 | 3 | 1.54804 / 45.75 | element 1, patent surface 10 |
| 2 | -7.416 | 1.5 | 1.80784 / 40.74 | element 2, patent surface 9 |
| 3 | 58.806 | 8.66 | air | patent surface 8 |
| 4 | 12.37 | 3.5 | 1.71687 / 47.98 | element 3, patent surface 7 |
| 5 | -5.99 | 1.5 | 1.80491 / 25.42 | element 4, patent surface 6 |
| 6 | 79.707 | 0.1 | air | patent surface 5 |
| 7 | 6.707 | 2 | 1.78833 / 50.47 | element 5, patent surface 4 |
| 8 | 36.05 | 0.25 | air | patent surface 3 |
| 9 | 3.885 | 4 | 1.78833 / 50.47 | element 6, patent surface 2 |
| 10 | 2.424 | 0.6607 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.58 | mm | 0.0183 | printed | table or the text next to it |

## Printed but not compared

- Distance from the object plane to the first surface: 0.7226.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image field with the diameter 24 and a magnification of 40.
