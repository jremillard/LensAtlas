# Microscope objective, 13 elements, 1 mm, NA 1.37

- lens: US4232940A/embodiment-1
- source: US4232940A
- example: Embodiment 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 1.37
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective from the patent "Objective lens system for microscopes". It has 13 elements
with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side of the
specimen 1.37. The printed magnification is 100. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 2.74.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.1388 | 1.0934 | 1.50378 / 66.8 | element 1, patent surface 19 |
| 2 | 3.8974 | 1.4803 | 1.78472 / 25.7 | element 2, patent surface 18 |
| 3 | -20.0448 | 5.3931 | air | patent surface 17 |
| 4 | -3.6272 | 0.6143 | 1.6134 / 43.8 | element 3, patent surface 16 |
| 5 | 5.0522 | 2.2727 | 1.43389 / 95.2 | element 4, patent surface 15 |
| 6 | -3.32 | 0.0614 | air | patent surface 14 |
| 7 | 102.7113 | 0.6143 | 1.6134 / 43.8 | element 5, patent surface 13 |
| 8 | 4.4238 | 2.6044 | 1.43389 / 95.2 | element 6, patent surface 12 |
| 9 | -3.3477 | 0.6143 | 1.6134 / 43.8 | element 7, patent surface 11 |
| 10 | -8.519 | 0.5344 | air | patent surface 10 |
| 11 | 5.9386 | 3.317 | 1.43389 / 95.2 | element 8, patent surface 9 |
| 12 | -4.355 | 0.6143 | 1.74 / 31.7 | element 9, patent surface 8 |
| 13 | 6.6972 | 3.016 | 1.755 / 52.3 | element 10, patent surface 7 |
| 14 | -7.4939 | 0.0307 | air | patent surface 6 |
| 15 | 3.5319 | 1.5971 | 1.72342 / 38 | element 11, patent surface 5 |
| 16 | 7.0921 | 0.0123 | air | patent surface 4 |
| 17 | 1.6929 | 1.7568 | 1.883 / 40.8 | element 12, patent surface 3 |
| 18 | 0.4607 | 0.4484 | 1.51742 / 52.3 | element 13, patent surface 2 |
| 19 | infinity | 0.18678 | 1.515 / 43 | patent surface 1, immersion oil, index assumed, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not give the index of the immersion oil. The value here is a usual one. No
  expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to a field number of 30, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
