# Microscope objective, 7 elements, 1 mm, NA 0.4

- lens: US4624535A/embodiment-2
- source: US4624535A
- example: Embodiment 2
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
microscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm, the
numerical aperture on the side of the specimen 0.4. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.8.
- Field: image heights up to 0.07.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.681 | 1.095 | 1.7495 / 35.27 | element 1, patent surface 12 |
| 2 | -1.242 | 0.9 | air | patent surface 11 |
| 3 | 25.58 | 0.363 | 1.497 / 81.61 | element 2, patent surface 10 |
| 4 | -2.442 | 0.16 | air | patent surface 9 |
| 5 | 3.486 | 0.509 | 1.497 / 81.61 | element 3, patent surface 8 |
| 6 | -1.454 | 0.326 | 1.74 / 31.7 | element 4, patent surface 7 |
| 7 | 13.374 | 0.411 | air | patent surface 6 |
| 8 | 1.427 | 0.409 | 1.58904 / 53.2 | element 5, patent surface 5 |
| 9 | 15.57 | 0.143 | air | patent surface 4 |
| 10 | 1.06 | 0.451 | 1.6968 / 56.49 | element 6, patent surface 3 |
| 11 | -2.472 | 0.228 | 1.64769 / 33.8 | element 7, patent surface 2 |
| 12 | 0.67 | 0.521 | air | patent surface 1 |
| 13 | infinity | 0.022 | 1.523 / 58.7 | cover glass, index assumed, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.022 after the last surface: the paraxial focus is at -0.056312. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cover glass is not printed next to the lens. 1.523 is the usual value. No
  expected value of the lens itself depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 10.56, at a magnification of
  20. The table is scaled to a focal length of 1. The patent does not print the real focal length.
  It follows as 7.547 from the text, which gives a cover glass of 2 mm as 0.265 of the focal length.
  The height here is 10.56 divided by both.
