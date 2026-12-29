# Microscope objective, 10 elements, 9 mm, NA 0.8

- lens: US11048071B2/embodiment-3
- source: US11048071B2
- example: Embodiment 3
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 10
elements with spherical surfaces only. The focal length is 9 mm, the numerical aperture on the side
of the specimen 0.8. The printed magnification is 20.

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
- Field: image heights up to 0.6625.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.7423 | 3.2462 | 1.738 / 32.26 | element 1, patent surface 19 |
| 2 | 19.5016 | 0.1886 | air | patent surface 18 |
| 3 | 11.5747 | 2.4854 | 1.58913 / 61.14 | element 2, patent surface 17 |
| 4 | 6.1396 | 5 | air | patent surface 16 |
| 5 | -7.7482 | 1.5 | 1.63775 / 42.41 | element 3, patent surface 15 |
| 6 | 22.0444 | 5.3638 | 1.43875 / 94.93 | element 4, patent surface 14 |
| 7 | -9.85 | 0.2448 | air | patent surface 13 |
| 8 | 13.3781 | 5.1722 | 1.43875 / 94.93 | element 5, patent surface 12 |
| 9 | -20.0426 | 1.5 | 1.63775 / 42.41 | element 6, patent surface 11 |
| 10 | 10.6104 | 4.9835 | 1.43875 / 94.93 | element 7, patent surface 10 |
| 11 | -38.8862 | 4.6645 | air | patent surface 9 |
| 12 | 28.081 | 3.8574 | 1.43875 / 94.93 | element 8, patent surface 8 |
| 13 | -23.7065 | 0.3283 | air | patent surface 7 |
| 14 | 7.7412 | 4.0708 | 1.43875 / 94.66 | element 9, patent surface 6 |
| 15 | 21.3731 | 0.3439 | air | patent surface 5 |
| 16 | 4.9459 | 5.1142 | 1.603 / 65.44 | element 10, patent surface 4 |
| 17 | 3.1485 | 1.17 | air | patent surface 3 |
| 18 | infinity | 0.17 | 1.52397 / 54.41 | patent surface 2 |
| 19 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.036 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 5 to 17 |  | 5.95 | mm | 0.0476 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 4 |  | 114.85 | mm | 0.919 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 1.17 and magnification 20: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.8 gives an RMS wavefront error of 0.014
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints a field number of 26.5 and a magnification of 20.
