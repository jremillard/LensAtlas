# Microscope objective, 16 elements, 1.2 mm, NA 0.65

- lens: US6069744A/example-5
- source: US6069744A
- example: Example 5
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.2
- numerical_aperture: 0.65
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscopic objective having a
long working distance". It has 16 elements with spherical surfaces only. The focal length is 1.2 mm,
the numerical aperture on the side of the specimen 0.65. The printed magnification is 150.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 1.56.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.5 | 0.5 | 1.7432 / 49.34 | element 1, patent surface 25 |
| 2 | 2.3996 | 2 | 1.64769 / 33.79 | element 2, patent surface 24 |
| 3 | -3.9682 | 2.9474 | air | patent surface 23 |
| 4 | -3.537 | 0.5 | 1.51633 / 64.14 | element 3, patent surface 22 |
| 5 | 6.3325 | 4.6383 | air | patent surface 21 |
| 6 | -3.858 | 2.3538 | 1.83481 / 42.72 | element 4, patent surface 20 |
| 7 | -9.2424 | 6.4929 | 1.84666 / 23.78 | element 5, patent surface 19 |
| 8 | -7.5299 | 3.6928 | air | patent surface 18 |
| 9 | -18.8951 | 1.2645 | 1.74 / 31.71 | element 6, patent surface 17 |
| 10 | 12.6963 | 8.5 | 1.43875 / 94.99 | element 7, patent surface 16 |
| 11 | -7.2754 | 1.4 | 1.7185 / 33.52 | element 8, patent surface 15 |
| 12 | -18.6208 | 0.2 | air | patent surface 14 |
| 13 | 405.412 | 5.2 | 1.43875 / 94.99 | element 9, patent surface 13 |
| 14 | -15.3915 | 0.2 | air | patent surface 12 |
| 15 | 279.5065 | 2 | 1.6134 / 43.84 | element 10, patent surface 11 |
| 16 | 15.2716 | 6.8 | 1.43875 / 94.99 | element 11, patent surface 10 |
| 17 | -39.5687 | 0.2 | air | patent surface 9 |
| 18 | 20.2299 | 6.8 | 1.43875 / 94.99 | element 12, patent surface 8 |
| 19 | -25.716 | 2.2 | 1.6134 / 43.84 | element 13, patent surface 7 |
| 20 | 21.9873 | 6.4 | 1.43875 / 94.99 | element 14, patent surface 6 |
| 21 | -22.8457 | 0.2 | air | patent surface 5 |
| 22 | 20.0956 | 2.7 | 1.834 / 37.16 | element 15, patent surface 4 |
| 23 | 40.5426 | 0.2 | air | patent surface 3 |
| 24 | 7.1454 | 3 | 1.834 / 37.16 | element 16, patent surface 2 |
| 25 | 8.0159 | 8 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8 | mm | 0.032 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 150: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.65 gives an RMS wavefront error of 0.021
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
