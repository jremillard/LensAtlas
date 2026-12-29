# Microscope objective, 7 elements, 1 mm, NA 0.95

- lens: US4059342A/example-1
- source: US4059342A
- example: Example 1
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.95
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective with
correcting means". It has 7 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.95. The printed magnification is 60.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.9.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.8456 | 0.7584 | 1.48656 / 84.5 | element 1, patent surface 12 |
| 2 | -1.2289 | 0.1724 | 1.64 / 60.2 | element 2, patent surface 11 |
| 3 | -6.1689 | 0.0689 | air | patent surface 10 |
| 4 | 4.445 | 0.5171 | 1.618 / 63.4 | element 3, patent surface 9 |
| 5 | -73.2347 | 0.1724 | air | patent surface 8 |
| 6 | 1.3354 | 1.0686 | 1.43389 / 95.2 | element 4, patent surface 7 |
| 7 | -1.7615 | 0.1724 | 1.74 / 31.7 | element 5, patent surface 6 |
| 8 | 49.3888 | 0.1551 | air | patent surface 5 |
| 9 | 1.1717 | 0.4137 | 1.43389 / 95.2 | element 6, patent surface 4 |
| 10 | 8.7677 | 0.0172 | air | patent surface 3 |
| 11 | 0.5966 | 0.586 | 1.7725 / 49.6 | element 7, patent surface 2 |
| 12 | 0.7729 | 0.11417 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
