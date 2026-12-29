# Microscope objective, 12 elements, 45 mm, NA 0.28

- lens: US11002950B2/objective-1
- source: US11002950B2
- example: Objective 1
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.28
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 12
elements with spherical surfaces only. The focal length is 45 mm, the numerical aperture on the side
of the specimen 0.28. The printed magnification is 4.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 25.2.
- Field: image heights up to 3.75.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.3084 | 4.7504 | 1.497 / 81.54 | element 1, patent surface 19 |
| 2 | -813.6555 | 0.1 | air | patent surface 18 |
| 3 | 36.1714 | 5.6212 | 1.497 / 81.54 | element 2, patent surface 17 |
| 4 | -121.6762 | 3.7458 | 1.48749 / 70.23 | element 3, patent surface 16 |
| 5 | 69.1104 | 0.1 | air | patent surface 15 |
| 6 | 22.236 | 7.5166 | 1.43875 / 94.93 | element 4, patent surface 14 |
| 7 | -67.166 | 8.1854 | 1.6968 / 55.53 | element 5, patent surface 13 |
| 8 | 9.0597 | 5.6013 | air | patent surface 12 |
| 9 | -17.1025 | 1.4027 | 1.61336 / 44.49 | element 6, patent surface 11 |
| 10 | 34.7339 | 6.2309 | 1.43875 / 94.93 | element 7, patent surface 10 |
| 11 | -18.1966 | 0.1 | air | patent surface 9 |
| 12 | 31.0716 | 3.0956 | 1.755 / 52.32 | element 8, patent surface 8 |
| 13 | 16.3222 | 9.3094 | 1.497 / 81.54 | element 9, patent surface 7 |
| 14 | -9.7269 | 5.9111 | 1.48749 / 70.23 | element 10, patent surface 6 |
| 15 | -17.5309 | 0.1 | air | patent surface 5 |
| 16 | 20.8816 | 7.6698 | 1.6779 / 55.34 | element 11, patent surface 4 |
| 17 | 15.769 | 7.1907 | 1.755 / 52.32 | element 12, patent surface 3 |
| 18 | 20.3849 | 5 | air | patent surface 2 |
| 19 | infinity | 0.17 | 1.521 / 56.02 | patent surface 1 |
| 20 | infinity | 0 | air | patent surface 0, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 12 to 18 |  | 18.83 | mm | 0.151 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 6 to 11 |  | -18.58 | mm | 0.149 | printed | text or table, f2 or fG2 |
| fg3 | focal length of lens group 3 of the patent, surfaces 1 to 5 |  | 43.12 | mm | 0.345 | printed | text or table, f3 or fG3 |

## Printed but not compared

- Working distance 5 and magnification 4: not a property of the lens alone, because it depends on
  the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.28 gives an RMS wavefront error of 0.013
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 30 and a magnification of 4.
