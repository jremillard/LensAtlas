# Microscope objective, 14 elements, 18 mm, NA 0.8

- lens: US7646542B2/embodiment-1
- source: US7646542B2
- example: Embodiment 1
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- numerical_aperture: 0.8
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Microscope objective lens". It has 14
elements with spherical surfaces only. The focal length is 18 mm, the numerical aperture on the side
of the specimen 0.8.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 28.8.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.4292 | 5.5916 | 1.673 / 38.15 | element 1, patent surface 23 |
| 2 | infinity | 3.3 | 1.51633 / 64.14 | element 2, patent surface 22 |
| 3 | 52.7292 | 0.5298 | air | patent surface 21 |
| 4 | 14.2704 | 6.8611 | 1.43875 / 94.93 | element 3, patent surface 20 |
| 5 | 28.6362 | 2.4 | 1.788 / 47.37 | element 4, patent surface 19 |
| 6 | 10.6688 | 8.7105 | air | patent surface 18 |
| 7 | -15.8401 | 2.1 | 1.6134 / 44.27 | element 5, patent surface 17 |
| 8 | 35.4936 | 6.337 | 1.43875 / 94.93 | element 6, patent surface 16 |
| 9 | -17.755 | 0.4918 | air | patent surface 15 |
| 10 | 21.5268 | 8.8294 | 1.43875 / 94.93 | element 7, patent surface 14 |
| 11 | -15.6187 | 2.3 | 1.7725 / 49.6 | element 8, patent surface 13 |
| 12 | infinity | 0.4775 | air | patent surface 12 |
| 13 | 32.0412 | 2.9889 | 1.43875 / 94.93 | element 9, patent surface 11 |
| 14 | infinity | 1.9779 | air | patent surface 10 |
| 15 | -192.794 | 2.4 | 1.7725 / 49.6 | element 10, patent surface 9 |
| 16 | 28.7977 | 7.8237 | 1.43875 / 94.93 | element 11, patent surface 8 |
| 17 | -21.7103 | 0.1139 | air | patent surface 7 |
| 18 | 21.451 | 4.4184 | 1.497 / 81.54 | element 12, patent surface 6 |
| 19 | infinity | 0.4246 | air | patent surface 5 |
| 20 | 11.3001 | 6.1369 | 1.603 / 65.44 | element 13, patent surface 4 |
| 21 | 8.8338 | 0.7875 | air | patent surface 3 |
| 22 | 8.0452 | 7.7502 | 1.7865 / 50 | element 14, patent surface 2 |
| 23 | 7.3878 | 1.36681 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | Table 1, f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a largest image height of 11, but no magnification.
