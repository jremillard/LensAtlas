# Microscope objective, 11 elements, 1 mm

- lens: US4505553A/embodiment-3
- source: US4505553A
- example: Embodiment 3
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Microscope objective". It has
11 elements with spherical surfaces only. The focal length is 1 mm. The printed magnification is
100.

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
- Entrance pupil diameter 1.86.
- Field: image heights up to 0.0787.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.3317 | 0.9809 | 1.752 / 45 | element 1, patent surface 17 |
| 2 | 2.166 | 1.0563 | 1.84666 / 23.88 | element 2, patent surface 16 |
| 3 | -16.0934 | 1.1483 | air | patent surface 15 |
| 4 | 117.5136 | 0.4695 | 1.71852 / 33.5 | element 3, patent surface 14 |
| 5 | 2.8496 | 2.6153 | 1.43389 / 95.15 | element 4, patent surface 13 |
| 6 | -6.7604 | 0.0587 | air | patent surface 12 |
| 7 | 10.3999 | 0.5869 | 1.6935 / 53.23 | element 5, patent surface 11 |
| 8 | 4.9619 | 1.5519 | 1.497 / 81.61 | element 6, patent surface 10 |
| 9 | -9.4942 | 0.0587 | air | patent surface 9 |
| 10 | 4.0711 | 2.4354 | 1.43389 / 95.15 | element 7, patent surface 8 |
| 11 | -4.001 | 0.7042 | 1.6445 / 40.8 | element 8, patent surface 7 |
| 12 | 3.0068 | 2.1977 | 1.617 / 62.79 | element 9, patent surface 6 |
| 13 | -6.7936 | 0.0587 | air | patent surface 5 |
| 14 | 2.3535 | 1.2046 | 1.497 / 81.61 | element 10, patent surface 4 |
| 15 | 4.4131 | 0.0411 | air | patent surface 3 |
| 16 | 1.0586 | 1.2105 | 1.60311 / 60.7 | element 11, patent surface 2 |
| 17 | 0.8346 | 0.3286 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table or the text next to it |

## Printed but not compared

- Distance of 0.3286 after the last surface: the paraxial focus is at 0.31862. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 100: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 7.87 in units of the focal
  length, at a magnification of 100, and the light is traced backwards here.
- Aperture: it is 2 × focal length × numerical aperture, with the numerical aperture of 0.93 at the
  plots of the patent.
