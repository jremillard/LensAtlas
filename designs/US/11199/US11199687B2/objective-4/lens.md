# Microscope objective, 12 elements, 8.9988 mm, NA 0.85

- lens: US11199687B2/objective-4
- source: US11199687B2
- example: Objective 4
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.9988
- numerical_aperture: 0.85
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Dry objective". It has 12 elements
with spherical surfaces only. The focal length is 8.9988 mm, the numerical aperture on the side of
the specimen 0.85. The printed magnification is 20.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.298.
- Field: image heights up to 0.6625.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.7409 | 2.9988 | 1.74341 / 32.26 | element 1, patent surface 21 |
| 2 | 21.0854 | 1.3242 | air | patent surface 20 |
| 3 | 13.4504 | 2.6098 | 1.69841 / 59 | element 2, patent surface 19 |
| 4 | 8.3089 | 5 | air | patent surface 18 |
| 5 | -10.9614 | 1.1435 | 1.64132 / 42.41 | element 3, patent surface 17 |
| 6 | 67.6 | 4.1074 | 1.43985 / 94.93 | element 4, patent surface 16 |
| 7 | -16.3026 | 0.2492 | air | patent surface 15 |
| 8 | 29.7436 | 5.9691 | 1.43985 / 94.93 | element 5, patent surface 14 |
| 9 | -9.93 | 1 | 1.69841 / 59 | element 6, patent surface 13 |
| 10 | -22.7822 | 0.9421 | air | patent surface 12 |
| 11 | 15.2057 | 4.7007 | 1.43985 / 94.93 | element 7, patent surface 11 |
| 12 | -15.2557 | 1 | 1.64132 / 42.41 | element 8, patent surface 10 |
| 13 | 11.6092 | 6.0293 | 1.43985 / 94.93 | element 9, patent surface 9 |
| 14 | -27.1383 | 1.7119 | air | patent surface 8 |
| 15 | 20.2765 | 2.7596 | 1.59446 / 68.3 | element 10, patent surface 7 |
| 16 | -33.4843 | 0.2469 | air | patent surface 6 |
| 17 | 5.2556 | 3.1935 | 1.59446 / 68.3 | element 11, patent surface 5 |
| 18 | 9.0625 | 0.2458 | air | patent surface 4 |
| 19 | 6.4593 | 3.4603 | 1.69841 / 59 | element 12, patent surface 3 |
| 20 | 2.8204 | 0.6993 | air | patent surface 2 |
| 21 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 22 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.9988 | mm | 0.036 | printed | table or the text next to it |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.85 gives an RMS wavefront error of 0.003
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 13.25, at a magnification of
  20, and the light is traced backwards here.
