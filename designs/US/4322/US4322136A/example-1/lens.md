# Microscope objective, 7 elements, 1 mm, NA 0.3

- lens: US4322136A/example-1
- source: US4322136A
- example: Example 1
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens
system". It has 7 elements with spherical surfaces only. The focal length is 1 mm, the numerical
aperture on the side of the specimen 0.3. The printed magnification is 10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.6.
- Field: image heights up to 0.0842.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.646 | 0.165 | 1.729 / 54.7 | element 1, patent surface 12 |
| 2 | -15.702 | 0.011 | air | patent surface 11 |
| 3 | 0.376 | 0.17 | 1.493 / 81.9 | element 2, patent surface 10 |
| 4 | -3.22 | 0.122 | 1.719 / 33.5 | element 3, patent surface 9 |
| 5 | 0.199 | 0.131 | air | patent surface 8 |
| 6 | -0.274 | 0.312 | 1.74 / 31.7 | element 4, patent surface 7 |
| 7 | 1.431 | 0.149 | 1.493 / 81.9 | element 5, patent surface 6 |
| 8 | -0.467 | 0.011 | air | patent surface 5 |
| 9 | 9.262 | 0.091 | 1.804 / 46.6 | element 6, patent surface 4 |
| 10 | -1.483 | 0.011 | air | patent surface 3 |
| 11 | 0.618 | 0.201 | 1.773 / 49.6 | element 7, patent surface 2 |
| 12 | -5.203 | 0.356 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to a field number of 30, at a magnification of 10.
  The table is scaled to a focal length of 1. The patent does not print the real focal length. It
  follows as 17.82 from the working distance of 8.0 mm in the text. The height here is half the
  field number, divided by both.
