# Microscope objective, 8 elements, 137.4 mm, NA 0.03

- lens: US4027951A/example-iv
- source: US4027951A
- example: Example IV
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 137.4
- numerical_aperture: 0.03
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K.K. from the patent "Parfocal low-magnification microscope
objective lens systems". It has 8 elements with spherical surfaces only. The focal length is 137.4
mm, the numerical aperture on the side of the specimen 0.03.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.2441.
- Field: image heights up to 9.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.28 | 3.2 | 1.50032 / 81.9 | element 1, patent surface 14 |
| 2 | -17 | 0.6 | 1.74 / 28.2 | element 2, patent surface 13 |
| 3 | -105 | 0.1 | air | patent surface 12 |
| 4 | 13.32 | 2 | 1.62374 / 47 | element 3, patent surface 11 |
| 5 | 51 | 16.5 | air | patent surface 10 |
| 6 | -4.6 | 0.8 | 1.713 / 53.9 | element 4, patent surface 9 |
| 7 | 9 | 0.5 | air | patent surface 8 |
| 8 | -9 | 0.7 | 1.713 / 53.9 | element 5, patent surface 7 |
| 9 | 9 | 1.5 | 1.7552 / 27.5 | element 6, patent surface 6 |
| 10 | -21 | 15 | air | patent surface 5 |
| 11 | -21 | 2.2 | 1.62041 / 60.3 | element 7, patent surface 4 |
| 12 | -14.2 | 0.1 | air | patent surface 3 |
| 13 | 320 | 3.2 | 1.6228 / 56.9 | element 8, patent surface 2 |
| 14 | -26.3 | 2.1 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 137.401 | mm | 0.55 | printed | table or the text next to it |

## Printed but not compared

- Distance of 2.1 after the last surface: the paraxial focus is at -135.31. The specimen of the
  patent need not be in the focal plane, because the image can be at a finite distance, and rays far
  from the axis can focus at another place.
- Magnification 1: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.03 gives an RMS wavefront error of 0.008
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 9, at a magnification of 1,
  and the light is traced backwards here.
