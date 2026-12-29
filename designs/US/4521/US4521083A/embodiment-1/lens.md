# Microscope objective, 10 elements, 1 mm, NA 0.4

- lens: US4521083A/embodiment-1
- source: US4521083A
- example: Embodiment 1
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has
10 elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the
side of the specimen 0.4. The printed magnification is 20.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.8.
- Field: image heights up to 0.0665.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.809 | 0.4448 | 1.53172 / 48.9 | element 1, patent surface 16 |
| 2 | 24.911 | 0.278 | 1.78472 / 25.71 | element 2, patent surface 15 |
| 3 | -1.18 | 0.1101 | air | patent surface 14 |
| 4 | 0.65 | 0.3558 | 1.497 / 81.61 | element 3, patent surface 13 |
| 5 | -19.856 | 0.1001 | 1.68893 / 31.08 | element 4, patent surface 12 |
| 6 | 0.505 | 0.4003 | air | patent surface 11 |
| 7 | -0.5 | 0.1001 | 1.71736 / 29.51 | element 5, patent surface 10 |
| 8 | 2.582 | 0.4337 | 1.497 / 81.61 | element 6, patent surface 9 |
| 9 | -0.79 | 0.0111 | air | patent surface 8 |
| 10 | 2.075 | 0.2113 | 1.6968 / 56.49 | element 7, patent surface 7 |
| 11 | 1.277 | 0.5449 | 1.497 / 81.61 | element 8, patent surface 6 |
| 12 | -1.442 | 0.0167 | air | patent surface 5 |
| 13 | 1.639 | 0.2446 | 1.497 / 81.61 | element 9, patent surface 4 |
| 14 | 22.781 | 0.0111 | air | patent surface 3 |
| 15 | 1.134 | 0.1668 | 1.5927 / 35.29 | element 10, patent surface 2 |
| 16 | 1.74 | 1.334 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.334 | mm | 0.00534 | printed | printed distance to the object plane |

## Printed but not compared

- Magnification 20: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.4 gives an RMS wavefront error of 0.002
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 1.33 in units of the focal
  length, at a magnification of 20, and the light is traced backwards here.
