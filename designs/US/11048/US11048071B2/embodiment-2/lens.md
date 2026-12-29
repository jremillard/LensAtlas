# Microscope objective, 9 elements, 18 mm, NA 0.4

- lens: US11048071B2/embodiment-2
- source: US11048071B2
- example: Embodiment 2
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 9
elements with spherical surfaces only. The focal length is 18 mm, the numerical aperture on the side
of the specimen 0.4. The printed magnification is 10.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 1.325.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.7625 | 3.5314 | 1.43875 / 94.66 | element 1, patent surface 17 |
| 2 | 195.0855 | 0.2273 | air | patent surface 16 |
| 3 | 10.1943 | 4.1702 | 1.43875 / 94.66 | element 2, patent surface 15 |
| 4 | -71.5741 | 2.9004 | 1.51633 / 64.14 | element 3, patent surface 14 |
| 5 | 5.2712 | 5.7127 | air | patent surface 13 |
| 6 | -7.2585 | 4.4914 | 1.51633 / 64.14 | element 4, patent surface 12 |
| 7 | 9.1271 | 4.8105 | 1.43875 / 94.66 | element 5, patent surface 11 |
| 8 | -12.838 | 1.6875 | air | patent surface 10 |
| 9 | 18.5105 | 4.4917 | 1.43875 / 94.66 | element 6, patent surface 9 |
| 10 | -14.7711 | 0.2048 | air | patent surface 8 |
| 11 | 18.6394 | 2.8128 | 1.43875 / 94.66 | element 7, patent surface 7 |
| 12 | -126.8294 | 0.2018 | air | patent surface 6 |
| 13 | 10.5622 | 3.4815 | 1.497 / 81.54 | element 8, patent surface 5 |
| 14 | -12.2083 | 4.2261 | 1.61336 / 44.49 | element 9, patent surface 4 |
| 15 | 8.3949 | 3.714 | air | patent surface 3 |
| 16 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 2 |
| 17 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 6 to 15 |  | 9.92 | mm | 0.0794 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 5 |  | 88.91 | mm | 0.711 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 3.71 and magnification 10: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.003
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 26.5 and a magnification of 10.
