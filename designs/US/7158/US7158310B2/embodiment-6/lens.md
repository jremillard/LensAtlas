# Microscope objective, 13 elements, 4.5 mm, NA 0.9

- lens: US7158310B2/embodiment-6
- source: US7158310B2
- example: Embodiment 6
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens system for
microscope". It has 13 elements with spherical surfaces only. The focal length is 4.5 mm, the
numerical aperture on the side of the specimen 0.9. The printed magnification is 40.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.1.
- Field: image heights up to 0.3312.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.2338 | 2.15 | 1.738 / 32.26 | element 1, patent surface 22 |
| 2 | 8.909 | 2.5333 | air | patent surface 21 |
| 3 | infinity | 1 | 1.61336 / 44.49 | element 2, patent surface 20 |
| 4 | 4.5365 | 2.5 | air | patent surface 19 |
| 5 | -6.6201 | 1 | 1.48749 / 70.23 | element 3, patent surface 18 |
| 6 | 7.6651 | 3.2789 | 1.497 / 81.54 | element 4, patent surface 17 |
| 7 | -13.1997 | 0.2546 | air | patent surface 16 |
| 8 | 265.4354 | 2.5874 | 1.43875 / 94.93 | element 5, patent surface 15 |
| 9 | -8.8689 | 1.5 | 1.61336 / 44.49 | element 6, patent surface 14 |
| 10 | -15.3649 | 0.445 | air | patent surface 13 |
| 11 | 53.324 | 1.3013 | 1.43875 / 94.93 | element 7, patent surface 12 |
| 12 | -43.4784 | 0.3034 | air | patent surface 11 |
| 13 | 11.3411 | 4.9932 | 1.43875 / 94.93 | element 8, patent surface 10 |
| 14 | -9.0817 | 1.65 | 1.61336 / 44.49 | element 9, patent surface 9 |
| 15 | infinity | 0.7549 | air | patent surface 8 |
| 16 | 8.696 | 4.9892 | 1.43875 / 94.93 | element 10, patent surface 7 |
| 17 | -9.5704 | 1.5 | 1.61336 / 44.49 | element 11, patent surface 6 |
| 18 | -98.6582 | 1.45 | air | patent surface 5 |
| 19 | 14.6149 | 1.7643 | 1.43875 / 94.93 | element 12, patent surface 4 |
| 20 | -19.0258 | 0.144 | air | patent surface 3 |
| 21 | 3.0554 | 3.3998 | 1.755 / 52.32 | element 13, patent surface 2 |
| 22 | 2.4258 | 0.4 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.4 after the last surface: the paraxial focus is at 0.51666. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 40: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.9 gives an RMS wavefront error of 0.060
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 26.5 and a magnification of 40.
