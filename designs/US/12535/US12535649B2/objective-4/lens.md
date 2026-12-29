# Microscope objective, 14 elements, 3.6 mm, NA 0.8

- lens: US12535649B2/objective-4
- source: US12535649B2
- example: Objective 4
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Evident Corporation from the patent "Objective". It has 14 elements with
spherical surfaces only. The focal length is 3.6 mm, the numerical aperture on the side of the
specimen 0.8. The printed magnification is 50.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.76.
- Field: image heights up to 0.265.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.8152 | 0.796 | 1.80518 / 25.42 | element 1, patent surface 23 |
| 2 | -33.3089 | 4.548 | air | patent surface 22 |
| 3 | 39.7297 | 0.941 | 1.76182 / 26.52 | element 2, patent surface 21 |
| 4 | -10.8194 | 1 | 1.48749 / 70.23 | element 3, patent surface 20 |
| 5 | 4.1357 | 2.29 | air | patent surface 19 |
| 6 | -3.0222 | 2.57 | 1.65412 / 39.68 | element 4, patent surface 18 |
| 7 | -31.8644 | 4.711 | 1.56907 / 71.3 | element 5, patent surface 17 |
| 8 | -6.1484 | 0.2 | air | patent surface 16 |
| 9 | 241.4394 | 4.506 | 1.43875 / 94.66 | element 6, patent surface 15 |
| 10 | -6.0053 | 1 | 1.6134 / 44.27 | element 7, patent surface 14 |
| 11 | 11.4067 | 4.017 | 1.43875 / 94.66 | element 8, patent surface 13 |
| 12 | -16.9791 | 0.25 | air | patent surface 12 |
| 13 | 12.395 | 5.647 | 1.43875 / 94.66 | element 9, patent surface 11 |
| 14 | -14.6608 | 2.651 | 1.673 / 38.26 | element 10, patent surface 10 |
| 15 | -49.6209 | 2.208 | air | patent surface 9 |
| 16 | 19.4171 | 1.659 | 1.6134 / 44.27 | element 11, patent surface 8 |
| 17 | 8.0669 | 5.361 | 1.43875 / 94.66 | element 12, patent surface 7 |
| 18 | -37.1063 | 0.15 | air | patent surface 6 |
| 19 | 9.4401 | 2.031 | 1.56907 / 71.3 | element 13, patent surface 5 |
| 20 | 30.7266 | 0.2 | air | patent surface 4 |
| 21 | 5.5048 | 2.359 | 1.883 / 40.76 | element 14, patent surface 3 |
| 22 | 8.3496 | 3.906 | air | patent surface 2 |
| 23 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 13 to 22 |  | 8.824 | mm | 0.0706 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 12 |  | -17.901 | mm | 0.143 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 3.905 and magnification 50: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.8 gives an RMS wavefront error of 0.004
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an image height of 9.27 is 70% of the largest one, and a
  magnification of 50.
