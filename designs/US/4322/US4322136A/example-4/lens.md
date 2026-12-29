# Microscope objective, 8 elements, 1 mm, NA 0.3

- lens: US4322136A/example-4
- source: US4322136A
- example: Example 4
- type: microscope objective
- elements: 8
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
system". It has 8 elements with spherical surfaces only. The focal length is 1 mm, the numerical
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
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.702 | 0.144 | 1.623 / 57.1 | element 1, patent surface 14 |
| 2 | -10.967 | 0.011 | air | patent surface 13 |
| 3 | 0.417 | 0.205 | 1.434 / 95.2 | element 2, patent surface 12 |
| 4 | -3.761 | 0.107 | 1.645 / 40.6 | element 3, patent surface 11 |
| 5 | 0.239 | 0.207 | air | patent surface 10 |
| 6 | -0.323 | 0.3 | 1.785 / 26.2 | element 4, patent surface 9 |
| 7 | -3.59 | 0.278 | 1.517 / 69.6 | element 5, patent surface 8 |
| 8 | -0.606 | 0.011 | air | patent surface 7 |
| 9 | 1.878 | 0.164 | 1.497 / 81.6 | element 6, patent surface 6 |
| 10 | -1.039 | 0.011 | air | patent surface 5 |
| 11 | 0.99 | 0.161 | 1.497 / 81.6 | element 7, patent surface 4 |
| 12 | 49.84 | 0.011 | air | patent surface 3 |
| 13 | 0.627 | 0.192 | 1.804 / 46.6 | element 8, patent surface 2 |
| 14 | 0.729 | 0.36907 | air | patent surface 1, to the paraxial focus |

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
- Field: the plots of the patent are labelled up to a field number of 30, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
