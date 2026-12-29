# Microscope objective, 11 elements, 27.979 mm, NA 0.36

- lens: US10054779B2/embodiment-2
- source: US10054779B2
- example: Embodiment 2
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.979
- numerical_aperture: 0.36
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by Carl Zeiss Microscopy GmbH from the patent "Apochromatic microscope
objective". It has 11 elements with spherical surfaces only. The focal length is 27.979 mm, the
numerical aperture on the side of the specimen 0.36.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 20.145.
- Field: image heights up to 2.2.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.406 | 4 | 1.43985 / 94.49 | element 1, patent surface 18 |
| 2 | 98.743 | 0.1 | air | patent surface 17 |
| 3 | 16.944 | 4 | 1.59667 / 35.03 | element 2, patent surface 16 |
| 4 | 30.473 | 2 | 1.64132 / 42.2 | element 3, patent surface 15 |
| 5 | 8.636 | 6 | 1.43985 / 94.49 | element 4, patent surface 14 |
| 6 | 41.795 | 1.5 | air | patent surface 13 |
| 7 | -45.035 | 4.8 | 1.77621 / 49.36 | element 5, patent surface 12 |
| 8 | -12.531 | 3 | 1.61664 / 44.27 | element 6, patent surface 11 |
| 9 | 10.799 | 2.6 | air | patent surface 10 |
| 10 | 60.781 | 2 | 1.64132 / 42.2 | element 7, patent surface 9 |
| 11 | 9.286 | 7 | 1.59446 / 68 | element 8, patent surface 8 |
| 12 | -17.317 | 2 | air | patent surface 7 |
| 13 | -10.587 | 6 | 1.82017 / 46.37 | element 9, patent surface 6 |
| 14 | -12.437 | 0.1 | air | patent surface 5 |
| 15 | 22.449 | 4 | 1.59446 / 68 | element 10, patent surface 4 |
| 16 | -2208.291 | 0.1 | air | patent surface 3 |
| 17 | 11.02 | 4 | 1.4996 / 66.78 | element 11, patent surface 2 |
| 18 | 8.993 | 14.35219 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.979 | mm | 0.112 | printed | printed magnification 5.88, with the tube lens of this patent, f = 164.52 mm from its table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints an object field of 4.4.
