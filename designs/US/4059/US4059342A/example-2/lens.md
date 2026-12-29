# Microscope objective, 10 elements, 1 mm, NA 0.85

- lens: US4059342A/example-2
- source: US4059342A
- example: Example 2
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.85
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective with
correcting means". It has 10 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.85. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.7.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7173 | 0.2375 | 1.48749 / 70.1 | element 1, patent surface 16 |
| 2 | 1.8929 | 0.7126 | 1.43389 / 95.2 | element 2, patent surface 15 |
| 3 | -1.5637 | 0.2375 | 1.62041 / 60.3 | element 3, patent surface 14 |
| 4 | 82.7506 | 0.0499 | air | patent surface 13 |
| 5 | 3.9309 | 0.3563 | 1.43389 / 95.2 | element 4, patent surface 12 |
| 6 | 21.0727 | 3.0879 | air | patent surface 11 |
| 7 | -9.1119 | 0.5226 | 1.43389 / 95.2 | element 5, patent surface 10 |
| 8 | -1.2 | 0.1924 | 1.6134 / 43.8 | element 6, patent surface 9 |
| 9 | -2.8432 | 0.0238 | air | patent surface 8 |
| 10 | 1.877 | 0.3563 | 1.43389 / 95.2 | element 7, patent surface 7 |
| 11 | -8.076 | 0.0938 | air | patent surface 6 |
| 12 | 0.9157 | 0.4941 | 1.43389 / 95.2 | element 8, patent surface 5 |
| 13 | -12.6485 | 0.0974 | 1.6134 / 43.8 | element 9, patent surface 4 |
| 14 | 3.4209 | 0.0143 | air | patent surface 3 |
| 15 | 0.5202 | 0.6627 | 1.48656 / 84.5 | element 10, patent surface 2 |
| 16 | 0.2981 | 0.0509 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.85 gives an RMS wavefront error of 0.072
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
