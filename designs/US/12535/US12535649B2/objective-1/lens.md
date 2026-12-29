# Microscope objective, 13 elements, 3.6 mm, NA 0.77

- lens: US12535649B2/objective-1
- source: US12535649B2
- example: Objective 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- numerical_aperture: 0.77
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Objective". It has 13 elements with
spherical surfaces only. The focal length is 3.6 mm, the numerical aperture on the side of the
specimen 0.77. The printed magnification is 50.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.544.
- Field: image heights up to 0.265.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6986 | 2.122 | 1.7888 / 28.43 | element 1, patent surface 21 |
| 2 | -7.126 | 1.21 | 1.48749 / 70.23 | element 2, patent surface 20 |
| 3 | 4.4665 | 2.437 | air | patent surface 19 |
| 4 | -2.8444 | 2.57 | 1.65412 / 39.68 | element 3, patent surface 18 |
| 5 | 26.5773 | 5.033 | 1.56907 / 71.3 | element 4, patent surface 17 |
| 6 | -6.0569 | 0.2 | air | patent surface 16 |
| 7 | 65.9501 | 5.189 | 1.43875 / 94.66 | element 5, patent surface 15 |
| 8 | -6.4582 | 1.01 | 1.6134 / 44.27 | element 6, patent surface 14 |
| 9 | 10.2578 | 4.207 | 1.43875 / 94.66 | element 7, patent surface 13 |
| 10 | -22.5186 | 0.25 | air | patent surface 12 |
| 11 | 12.1348 | 5.904 | 1.43875 / 94.66 | element 8, patent surface 11 |
| 12 | -14.1869 | 2.398 | 1.65412 / 39.68 | element 9, patent surface 10 |
| 13 | -39.7597 | 0.2 | air | patent surface 9 |
| 14 | 20.8088 | 1.55 | 1.6134 / 44.27 | element 10, patent surface 8 |
| 15 | 7.7306 | 5.641 | 1.43875 / 94.66 | element 11, patent surface 7 |
| 16 | -44.3339 | 0.15 | air | patent surface 6 |
| 17 | 10.2529 | 2.125 | 1.56907 / 71.3 | element 12, patent surface 5 |
| 18 | 27.1526 | 0.2 | air | patent surface 4 |
| 19 | 5.4648 | 2.262 | 1.883 / 40.76 | element 13, patent surface 3 |
| 20 | 9.406 | 4.04 | air | patent surface 2 |
| 21 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 11 to 20 |  | 8.461 | mm | 0.0677 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 10 |  | -17.921 | mm | 0.143 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 4.04 and magnification 50: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.77 gives an RMS wavefront error of 0.006
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an image height of 9.27 is 70% of the largest one, and a
  magnification of 50.
