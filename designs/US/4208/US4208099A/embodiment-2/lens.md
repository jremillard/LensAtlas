# Microscope objective, 8 elements, 1 mm, NA 0.7

- lens: US4208099A/embodiment-2
- source: US4208099A
- example: Embodiment 2
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective lens
system". It has 8 elements with spherical surfaces only. The focal length is 1 mm, the numerical
aperture on the side of the specimen 0.7. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.4.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.2113 | 0.3427 | 1.6134 / 43.84 | element 1, patent surface 13 |
| 2 | -2.1142 | 0.9361 | 1.74077 / 27.79 | element 2, patent surface 12 |
| 3 | -1.9044 | 4.0669 | air | patent surface 11 |
| 4 | 4.0145 | 0.6391 | 1.497 / 81.6 | element 3, patent surface 10 |
| 5 | -2.2709 | 0.2458 | 1.80518 / 25.43 | element 4, patent surface 9 |
| 6 | -61.0911 | 0.0344 | air | patent surface 8 |
| 7 | 2.9691 | 0.9712 | 1.497 / 81.6 | element 5, patent surface 7 |
| 8 | -1.8277 | 0.3532 | 1.52682 / 51.12 | element 6, patent surface 6 |
| 9 | 80.9474 | 0.0246 | air | patent surface 5 |
| 10 | 1.859 | 0.7707 | 1.497 / 81.6 | element 7, patent surface 4 |
| 11 | 22.5264 | 0.0246 | air | patent surface 3 |
| 12 | 1.0741 | 1.1615 | 1.78472 / 25.71 | element 8, patent surface 2 |
| 13 | 0.6378 | 0.1654 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.1654 after the last surface: the paraxial focus is at 0.16788. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.7 gives an RMS wavefront error of 0.034
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 30, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
