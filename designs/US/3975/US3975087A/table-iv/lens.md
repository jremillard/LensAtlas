# Microscope objective, 4 elements, 44.609 mm, NA 0.1

- lens: US3975087A/table-iv
- source: US3975087A
- example: Table IV
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.609
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by American Optical Corporation from the patent "Four element microscope
objective". It has 4 elements with spherical surfaces only. The focal length is 44.609 mm, the
numerical aperture on the side of the specimen 0.1.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.9218.
- Field: image heights up to 3.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.44 | 3.25 | 1.48743 / 70.43 | element 1, patent surface 6 |
| 2 | -18.44 | 1.75 | 1.78444 / 26.1 | element 2, patent surface 5 |
| 3 | -41.67 | 24.382 | air | patent surface 4 |
| 4 | -10.76 | 1 | 1.48743 / 70.43 | element 3, patent surface 3 |
| 5 | 8.194 | 2 | 1.78444 / 26.1 | element 4, patent surface 2 |
| 6 | 38.25 | 8.3654 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.609 | mm | 0.178 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an image field with the diameter 24 and a magnification of 4.
