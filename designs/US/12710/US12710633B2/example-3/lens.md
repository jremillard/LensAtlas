# Microscope objective, 15 elements, 16.67 mm, NA 1

- lens: US12710633B2/example-3
- source: US12710633B2
- example: Example 3
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.67
- numerical_aperture: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens, microscope
device, and microscope optical system". It has 15 elements with spherical surfaces only. The focal
length is 16.67 mm, the numerical aperture on the side of the specimen 1. The printed magnification
is 12. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 33.34.
- Field: image heights up to 1.042.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.699 | 8.2 | 1.883 / 40.76 | element 1, patent surface 23 |
| 2 | -434.518 | 1.29 | 1.734 / 51.51 | element 2, patent surface 22 |
| 3 | 17.007 | 12 | air | patent surface 21 |
| 4 | -21.128 | 1.2 | 1.7292 / 54.61 | element 3, patent surface 20 |
| 5 | 66.192 | 6.8 | 1.4978 / 82.57 | element 4, patent surface 19 |
| 6 | -34.455 | 0.15 | air | patent surface 18 |
| 7 | 69.507 | 1.2 | 1.816 / 46.62 | element 5, patent surface 17 |
| 8 | 34.217 | 10 | 1.4343 / 95.02 | element 6, patent surface 16 |
| 9 | -44.923 | 0.3 | air | patent surface 15 |
| 10 | 34.377 | 9 | 1.4978 / 82.57 | element 7, patent surface 14 |
| 11 | -132.395 | 0.15 | air | patent surface 13 |
| 12 | 50.11 | 8 | 1.4339 / 95.25 | element 8, patent surface 12 |
| 13 | -63.797 | 1.8 | 1.7432 / 49.26 | element 9, patent surface 11 |
| 14 | 20.736 | 9.2 | 1.4978 / 82.57 | element 10, patent surface 10 |
| 15 | -125.876 | 0.15 | air | patent surface 9 |
| 16 | 26.675 | 7.8 | 1.4339 / 95.25 | element 11, patent surface 8 |
| 17 | -49.191 | 1.5 | 1.6935 / 53.21 | element 12, patent surface 7 |
| 18 | -100 | 0.15 | air | patent surface 6 |
| 19 | 13.857 | 5.2 | 1.5924 / 68.33 | element 13, patent surface 5 |
| 20 | 37.602 | 0.15 | air | patent surface 4 |
| 21 | 11.493 | 6.5 | 1.883 / 40.76 | element 14, patent surface 3 |
| 22 | 3.501 | 2 | 1.4585 / 67.85 | element 15, patent surface 2 |
| 23 | infinity | 2.3 | 1.33 | patent surface 1, water, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.67 | mm | 0.0667 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.3 | mm | 0.051 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 12: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1 gives an RMS wavefront error of 0.084
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent shows the coma up to an image height of 12.5 at a magnification of 12.
