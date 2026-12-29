# Microscope objective, 12 elements, 17.997 mm, NA 0.6

- lens: US10330908B2/objective-3
- source: US10330908B2
- example: Objective 3
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.997
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion objective". It has 12
elements with spherical surfaces only. The focal length is 17.997 mm, the numerical aperture on the
side of the specimen 0.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The focal length of a lens group that ends inside glass is 1 / power, as in the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 21.596.
- Field: image heights up to 1.1.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.1744 | 25.052 | 1.883 / 40.76 | element 1, patent surface 20 |
| 2 | 22.0945 | 2.266 | air | patent surface 19 |
| 3 | -37.763 | 2 | 1.48749 / 70.23 | element 2, patent surface 18 |
| 4 | 11.9898 | 6.627 | air | patent surface 17 |
| 5 | -10.2741 | 2.3 | 1.738 / 32.26 | element 3, patent surface 16 |
| 6 | -29.0327 | 3.81 | 1.804 / 46.58 | element 4, patent surface 15 |
| 7 | -15.842 | 0.3 | air | patent surface 14 |
| 8 | 43.9177 | 3.721 | 1.63775 / 42.41 | element 5, patent surface 13 |
| 9 | 37.5691 | 6.945 | 1.56907 / 71.3 | element 6, patent surface 12 |
| 10 | -26.9399 | 0.3 | air | patent surface 11 |
| 11 | 115.6453 | 5.417 | 1.43875 / 94.93 | element 7, patent surface 10 |
| 12 | -23.653 | 3.5 | 1.63775 / 42.41 | element 8, patent surface 9 |
| 13 | 23.8246 | 5.173 | 1.497 / 81.54 | element 9, patent surface 8 |
| 14 | -69.1963 | 0.3 | air | patent surface 7 |
| 15 | 40.477 | 3.75 | 1.63775 / 42.41 | element 10, patent surface 6 |
| 16 | 14.2275 | 5.916 | 1.56907 / 71.3 | element 11, patent surface 5 |
| 17 | 271.2603 | 0.5 | air | patent surface 4 |
| 18 | 19.2098 | 5.701 | 1.883 / 40.76 | element 12, patent surface 3 |
| 19 | infinity | 20 | 1.55 / 49.5 | patent surface 2 |
| 20 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.997 | mm | 0.072 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 8 to 18 |  | 19.072 | mm | 0.153 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 7 |  | -38.416 | mm | 0.307 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 20: not a property of the lens alone, because it depends on the tube length or
  tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.6 gives an RMS wavefront error of 0.007
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
