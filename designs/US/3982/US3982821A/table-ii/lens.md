# Microscope objective, 4 elements, 18.277 mm, NA 0.25

- lens: US3982821A/table-ii
- source: US3982821A
- example: Table II
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.277
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "Microscope objectives". It
has 4 elements with spherical surfaces only. The focal length is 18.277 mm, the numerical aperture
on the side of the specimen 0.25.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.1385.
- Field: image heights up to 1.2.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.605 | 3.5 | 1.58304 / 59.43 | element 1, patent surface 7 |
| 2 | -21.915 | 1.5 | 1.80491 / 25.42 | element 2, patent surface 6 |
| 3 | -2071.914 | 17.573 | air | patent surface 5 |
| 4 | 14.266 | 3 | 1.78816 / 47.37 | element 3, patent surface 4 |
| 5 | 38.204 | 0.1 | air | patent surface 3 |
| 6 | 8.219 | 5 | 1.78816 / 47.37 | element 4, patent surface 2 |
| 7 | 5.4325 | 3.61861 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.277 | mm | 0.0731 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image field with the diameter 24 and a magnification of 10.
