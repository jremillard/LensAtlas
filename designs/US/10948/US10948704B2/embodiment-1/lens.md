# Microscope objective, 8 elements, 45 mm, NA 0.16

- lens: US10948704B2/embodiment-1
- source: US10948704B2
- example: Embodiment 1
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- numerical_aperture: 0.16
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for a confocal microscope".
It has 8 elements with spherical surfaces only. The focal length is 45 mm, the numerical aperture on
the side of the specimen 0.16. The printed magnification is 4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.4.
- Field: image heights up to 3.32.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.0427 | 3.57 | 1.49846 / 81.54 | element 1, patent surface 14 |
| 2 | -185.9612 | 0.301 | air | patent surface 13 |
| 3 | 18.1858 | 3.897 | 1.43986 / 94.66 | element 2, patent surface 12 |
| 4 | -20.4365 | 1.561 | 1.48915 / 70.23 | element 3, patent surface 11 |
| 5 | 20.1257 | 0.471 | air | patent surface 10 |
| 6 | 8.5226 | 2.977 | 1.43986 / 94.66 | element 4, patent surface 9 |
| 7 | -36.266 | 2.523 | 1.75844 / 52.32 | element 5, patent surface 8 |
| 8 | 5.7177 | 2.746 | air | patent surface 7 |
| 9 | -7.3477 | 1.733 | 1.51825 / 64.14 | element 6, patent surface 6 |
| 10 | 10.1728 | 3.09 | 1.43986 / 94.66 | element 7, patent surface 5 |
| 11 | -9.8755 | 8.021 | air | patent surface 4 |
| 12 | 22.1977 | 3.268 | 1.51825 / 64.14 | element 8, patent surface 3 |
| 13 | -20.4097 | 13.244 | air | patent surface 2 |
| 14 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 1 |
| 15 | infinity | 0.00891 | air | patent surface 0, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 9 to 13 |  | 21.637 | mm | 0.173 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 8 |  | 56.531 | mm | 0.452 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Magnification 4: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.16 gives an RMS wavefront error of 0.008
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the patent prints that an object height of 1.99 is 0.6 of the largest one.
