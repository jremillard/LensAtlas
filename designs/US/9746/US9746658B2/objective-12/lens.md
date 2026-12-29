# Microscope objective, 17 elements, 9 mm, NA 0.9

- lens: US9746658B2/objective-12
- source: US9746658B2
- example: Objective 12
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for microscope". It has 17
elements with spherical surfaces only. The focal length is 9 mm, the numerical aperture on the side
of the specimen 0.9. The printed magnification is 20.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 16.2.
- Field: image heights up to 0.75.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 254.1359 | 0.983 | 1.497 / 81.54 | element 1, patent surface 31 |
| 2 | 31.4348 | 3.163 | air | patent surface 30 |
| 3 | -37.0824 | 0.8 | 1.497 / 81.54 | element 2, patent surface 29 |
| 4 | 80.8182 | 9.354 | air | patent surface 28 |
| 5 | 65.0281 | 3.191 | 1.6779 / 55.34 | element 3, patent surface 27 |
| 6 | -82.3763 | 0.1 | air | patent surface 26 |
| 7 | 20.2331 | 12.197 | 1.738 / 32.26 | element 4, patent surface 25 |
| 8 | 45.2675 | 0.8 | 1.48749 / 70.23 | element 5, patent surface 24 |
| 9 | 11.708 | 7.272 | air | patent surface 23 |
| 10 | -15.3887 | 0.8 | 1.63775 / 42.41 | element 6, patent surface 22 |
| 11 | -44.9455 | 0.1 | air | patent surface 21 |
| 12 | -45.0258 | 5.812 | 1.497 / 81.54 | element 7, patent surface 20 |
| 13 | -11.2096 | 0.8 | 1.63775 / 42.41 | element 8, patent surface 19 |
| 14 | -22.3981 | 0.2 | air | patent surface 18 |
| 15 | 46.3046 | 10.337 | 1.43875 / 94.93 | element 9, patent surface 17 |
| 16 | -14.342 | 0.8 | 1.63775 / 42.41 | element 10, patent surface 16 |
| 17 | -27.6315 | 0.1 | air | patent surface 15 |
| 18 | 38.5327 | 10.948 | 1.43875 / 94.93 | element 11, patent surface 14 |
| 19 | -19.583 | 0.8 | 1.63775 / 42.41 | element 12, patent surface 13 |
| 20 | 80.5777 | 8.491 | 1.43875 / 94.93 | element 13, patent surface 12 |
| 21 | -24.57 | 0.1 | air | patent surface 11 |
| 22 | 28.0702 | 2.94 | 1.497 / 81.54 | element 14, patent surface 10 |
| 23 | 55.323 | 0.1 | air | patent surface 9 |
| 24 | 19.4778 | 3.754 | 1.603 / 65.44 | element 15, patent surface 8 |
| 25 | 20.8962 | 0.1 | air | patent surface 7 |
| 26 | 12.776 | 3.652 | 1.6779 / 55.34 | element 16, patent surface 6 |
| 27 | 16.8701 | 1.258 | air | patent surface 5 |
| 28 | 13.0211 | 9.891 | 1.883 / 40.76 | element 17, patent surface 4 |
| 29 | 9.8587 | 1.39 | air | patent surface 3 |
| 30 | infinity | 0.15 | 1.521 / 56.02 | patent surface 2 |
| 31 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.009
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 30 and a magnification of 20.
