# Microscope objective, 4 elements, 1 mm, NA 0.1

- lens: US4101201A/lens-1
- source: US4101201A
- example: Lens table 1 of the patent
- type: microscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Low magnification microscope
objective". It has 4 elements with spherical surfaces only. The focal length is 1 mm, the numerical
aperture on the side of the specimen 0.1. The printed magnification is 3.973.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.2.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7532 | 0.0735 | 1.50378 / 66.8 | element 1, patent surface 6 |
| 2 | -0.3562 | 0.123 | 1.78472 / 25.7 | element 2, patent surface 5 |
| 3 | -0.714 | 0.253 | air | patent surface 4 |
| 4 | 0.5009 | 0.0527 | 1.71285 / 43.4 | element 3, patent surface 3 |
| 5 | -1.0278 | 0.0492 | 1.51633 / 64.1 | element 4, patent surface 2 |
| 6 | 0.2703 | 0.8434 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.8434 after the last surface: the paraxial focus is at 0.59563. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 3.973: not a property of the lens alone, because it depends on the tube length or
  tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.1 gives an RMS wavefront error of 0.001
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 21, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
