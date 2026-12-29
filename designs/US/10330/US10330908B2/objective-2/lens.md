# Microscope objective, 13 elements, 17.983 mm, NA 0.6

- lens: US10330908B2/objective-2
- source: US10330908B2
- example: Objective 2
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.983
- numerical_aperture: 0.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion objective". It has 13
elements with spherical surfaces only. The focal length is 17.983 mm, the numerical aperture on the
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 21.58.
- Field: image heights up to 1.1.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.2874 | 7.796 | 1.88306 / 40.76 | element 1, patent surface 21 |
| 2 | 52.8145 | 5.979 | 1.58916 / 61.14 | element 2, patent surface 20 |
| 3 | 17.8327 | 3.365 | air | patent surface 19 |
| 4 | -51.2154 | 2 | 1.43876 / 94.93 | element 3, patent surface 18 |
| 5 | 13.5162 | 6.441 | air | patent surface 17 |
| 6 | -12.3661 | 2.3 | 1.73806 / 32.26 | element 4, patent surface 16 |
| 7 | -36.2759 | 9.425 | 1.88306 / 40.76 | element 5, patent surface 15 |
| 8 | -21.5308 | 0.625 | air | patent surface 14 |
| 9 | 30.3231 | 3.65 | 1.63779 / 42.41 | element 6, patent surface 13 |
| 10 | 21.1002 | 10.971 | 1.49702 / 81.54 | element 7, patent surface 12 |
| 11 | -40.9618 | 0.3 | air | patent surface 11 |
| 12 | 389.9028 | 3.4 | 1.63779 / 42.41 | element 8, patent surface 10 |
| 13 | 19.471 | 12.352 | 1.43876 / 94.93 | element 9, patent surface 9 |
| 14 | -19.8226 | 3.5 | 1.63779 / 42.41 | element 10, patent surface 8 |
| 15 | -141.241 | 0.3 | air | patent surface 7 |
| 16 | 30.8376 | 3.75 | 1.65103 / 56.16 | element 11, patent surface 6 |
| 17 | 16.9651 | 7.571 | 1.5691 / 71.3 | element 12, patent surface 5 |
| 18 | -228.1039 | 0.5 | air | patent surface 4 |
| 19 | 25.6332 | 11.094 | 1.88306 / 40.76 | element 13, patent surface 3 |
| 20 | infinity | 19.999 | 1.55003 / 49.5 | patent surface 2 |
| 21 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.983 | mm | 0.0719 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 16 to 19 |  | 20.652 | mm | 0.165 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 15 |  | -382.618 | mm | 3.06 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 19.999: not a property of the lens alone, because it depends on the tube length
  or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.6 gives an RMS wavefront error of 0.007
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
