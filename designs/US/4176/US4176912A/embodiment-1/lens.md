# Microscope objective, 5 elements, 1 mm, NA 0.25

- lens: US4176912A/embodiment-1
- source: US4176912A
- example: Embodiment 1
- type: microscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Company Limited from the patent "Microscope objective lens
system". It has 5 elements with spherical surfaces only. The focal length is 1 mm, the numerical
aperture on the side of the specimen 0.25. The printed magnification is 10.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.5.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7572 | 0.1394 | 1.6583 / 57.33 | element 1, patent surface 10 |
| 2 | -4.1962 | 0.0057 | air | patent surface 9 |
| 3 | 0.5095 | 0.1268 | 1.618 / 63.38 | element 2, patent surface 8 |
| 4 | 2.3636 | 0.0075 | air | patent surface 7 |
| 5 | infinity | 0.3419 | 1.80518 / 25.43 | element 3, patent surface 6 |
| 6 | 0.2018 | 0.0522 | air | patent surface 5 |
| 7 | -0.3526 | 0.3327 | 1.62041 / 60.27 | element 4, patent surface 4 |
| 8 | -0.4692 | 0.0201 | air | patent surface 3 |
| 9 | 0.444 | 0.0746 | 1.6935 / 53.23 | element 5, patent surface 2 |
| 10 | -3.3023 | 0.4306 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.4306 after the last surface: the paraxial focus is at 0.33672. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 10: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.25 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 10.5, but the table is scaled
  to a focal length of 1 and the patent does not print the real one.
