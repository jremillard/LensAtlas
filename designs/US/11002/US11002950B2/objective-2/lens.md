# Microscope objective, 15 elements, 45 mm, NA 0.35

- lens: US11002950B2/objective-2
- source: US11002950B2
- example: Objective 2
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.35
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 15
elements with spherical surfaces only. The focal length is 45 mm, the numerical aperture on the side
of the specimen 0.35. The printed magnification is 4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 31.5.
- Field: image heights up to 3.75.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.8721 | 7.965 | 1.755 / 52.32 | element 1, patent surface 24 |
| 2 | 66.2821 | 2.9851 | 1.65412 / 39.68 | element 2, patent surface 23 |
| 3 | 344.2673 | 0.1 | air | patent surface 22 |
| 4 | 37.523 | 7.9831 | 1.43875 / 94.93 | element 3, patent surface 21 |
| 5 | -473.887 | 0.1 | air | patent surface 20 |
| 6 | 29.2068 | 11.0349 | 1.43875 / 94.93 | element 4, patent surface 19 |
| 7 | -112.9107 | 10.1457 | 1.6516 / 58.55 | element 5, patent surface 18 |
| 8 | 11.8433 | 2.9996 | air | patent surface 17 |
| 9 | -21.6635 | 1.3618 | 1.61336 / 44.49 | element 6, patent surface 16 |
| 10 | 16.9256 | 7.2911 | 1.43875 / 94.93 | element 7, patent surface 15 |
| 11 | -23.9625 | 0.1 | air | patent surface 14 |
| 12 | 82.8972 | 4.8199 | 1.43875 / 94.93 | element 8, patent surface 13 |
| 13 | -46.8362 | 0.1 | air | patent surface 12 |
| 14 | -118.9664 | 8.4043 | 1.6968 / 55.53 | element 9, patent surface 11 |
| 15 | 33.6197 | 14.5453 | 1.497 / 81.54 | element 10, patent surface 10 |
| 16 | -14.4057 | 5.1924 | 1.52249 / 59.84 | element 11, patent surface 9 |
| 17 | -21.6715 | 0.1 | air | patent surface 8 |
| 18 | 259.4907 | 2.4849 | 1.6968 / 55.53 | element 12, patent surface 7 |
| 19 | 57.0645 | 3 | 1.43875 / 94.93 | element 13, patent surface 6 |
| 20 | -93.3157 | 0.1 | air | patent surface 5 |
| 21 | 21.6693 | 10.0857 | 1.6516 / 58.55 | element 14, patent surface 4 |
| 22 | 32.8824 | 13.0344 | 1.755 / 52.32 | element 15, patent surface 3 |
| 23 | 21.3341 | 5 | air | patent surface 2 |
| 24 | infinity | 0.17 | 1.521 / 56.02 | patent surface 1 |
| 25 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 12 to 23 |  | 21.1215 | mm | 0.169 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 6 to 11 |  | -23.52 | mm | 0.188 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 5 |  | 57.194 | mm | 0.458 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Working distance 5 and magnification 4: not a property of the lens alone, because it depends on
  the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.35 gives an RMS wavefront error of 0.004
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 30 and a magnification of 4.
