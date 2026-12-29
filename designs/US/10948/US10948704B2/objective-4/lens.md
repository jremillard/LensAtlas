# Microscope objective, 15 elements, 2.999 mm, NA 1.41

- lens: US10948704B2/objective-4
- source: US10948704B2
- example: Objective 4
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.999
- numerical_aperture: 1.41
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for a confocal microscope".
It has 15 elements with spherical surfaces only. The focal length is 2.999 mm, the numerical
aperture on the side of the specimen 1.41. The printed magnification is 60. It is an immersion
objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The focal length of a lens group that ends inside glass is 1 / power, as in the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4572.
- Field: image heights up to 0.22.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7872 | 4.056 | 1.74341 / 32.26 | element 1, patent surface 25 |
| 2 | 160.5239 | 2.0396 | air | patent surface 24 |
| 3 | -15.9215 | 0.5 | 1.77621 / 49.6 | element 2, patent surface 23 |
| 4 | 4.4975 | 2.7792 | air | patent surface 22 |
| 5 | -3.3871 | 3.016 | 1.83945 / 42.73 | element 3, patent surface 21 |
| 6 | -21.2446 | 3.339 | 1.57098 / 71.3 | element 4, patent surface 20 |
| 7 | -6.2225 | 0.15 | air | patent surface 19 |
| 8 | -96.6908 | 2.165 | 1.57098 / 71.3 | element 5, patent surface 18 |
| 9 | -11.8705 | 0.15 | air | patent surface 17 |
| 10 | 71.7589 | 0.5 | 1.61664 / 44.49 | element 6, patent surface 16 |
| 11 | 7.4439 | 7.02 | 1.43986 / 94.66 | element 7, patent surface 15 |
| 12 | -8.9209 | 0.5 | 1.64132 / 42.41 | element 8, patent surface 14 |
| 13 | -38.1374 | 0.15 | air | patent surface 13 |
| 14 | 12.8588 | 5.162 | 1.43986 / 94.66 | element 9, patent surface 12 |
| 15 | -16.5897 | 0.5 | 1.64132 / 42.41 | element 10, patent surface 11 |
| 16 | 11.9163 | 5.046 | 1.43986 / 94.66 | element 11, patent surface 10 |
| 17 | -31.1937 | 0.15 | air | patent surface 9 |
| 18 | 25.3193 | 3.895 | 1.43986 / 94.66 | element 12, patent surface 8 |
| 19 | -18.406 | 0.15 | air | patent surface 7 |
| 20 | 14.9285 | 1.963 | 1.57098 / 71.3 | element 13, patent surface 6 |
| 21 | 78.3319 | 0.15 | air | patent surface 5 |
| 22 | 4.1166 | 5.348 | 1.83945 / 42.73 | element 14, patent surface 4 |
| 23 | 1.319 | 0.54 | 1.51825 / 64.14 | element 15, patent surface 3 |
| 24 | infinity | 0.18 | 1.51793 / 41 | patent surface 2 |
| 25 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 26 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.999 | mm | 0.012 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 5 to 23 |  | 2.511 | mm | 0.0201 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 4 |  | -27.949 | mm | 0.224 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Magnification 60: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.41 gives an RMS wavefront error of 0.015
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an object height of 0.13 is 0.6 of the largest one.
