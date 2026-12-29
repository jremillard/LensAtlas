# Microscope objective, 8 elements, 1 mm, NA 0.7

- lens: US4208099A/embodiment-4
- source: US4208099A
- example: Embodiment 4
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
| 1 | -1.1734 | 0.3517 | 1.6134 / 43.84 | element 1, patent surface 13 |
| 2 | -5.6938 | 0.9516 | 1.7495 / 35.27 | element 2, patent surface 12 |
| 3 | -1.9263 | 3.9939 | air | patent surface 11 |
| 4 | 3.2426 | 0.6328 | 1.4925 / 81.9 | element 3, patent surface 10 |
| 5 | -2.1982 | 0.2434 | 1.80518 / 25.43 | element 4, patent surface 9 |
| 6 | 149.0899 | 0.0341 | air | patent surface 8 |
| 7 | 2.6376 | 0.9031 | 1.4925 / 81.9 | element 5, patent surface 7 |
| 8 | -1.6493 | 0.2872 | 1.5213 / 52.55 | element 6, patent surface 6 |
| 9 | 13.3607 | 0.0243 | air | patent surface 5 |
| 10 | 1.6702 | 0.6167 | 1.4925 / 81.9 | element 7, patent surface 4 |
| 11 | 127.6624 | 0.0243 | air | patent surface 3 |
| 12 | 0.9776 | 1.0304 | 1.78472 / 25.71 | element 8, patent surface 2 |
| 13 | 0.5775 | 0.1638 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.1638 after the last surface: the paraxial focus is at 0.16603. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.7 gives an RMS wavefront error of 0.035
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to a field number of 30, but the table is scaled to
  a focal length of 1 and the patent does not print the real one.
