# Microscope objective, 9 elements, 108.68 mm, NA 0.03

- lens: US4027951A/example-iii
- source: US4027951A
- example: Example III
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 108.68
- numerical_aperture: 0.03
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K.K. from the patent "Parfocal low-magnification microscope
objective lens systems". It has 9 elements with spherical surfaces only. The focal length is 108.68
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.5206.
- Field: image heights up to 9.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.419 | 2.2 | 1.50032 / 81.9 | element 1, patent surface 15 |
| 2 | -25.3 | 0.8 | 1.67163 / 38.8 | element 2, patent surface 14 |
| 3 | -51 | 0.2 | air | patent surface 13 |
| 4 | 17.335 | 2.1 | 1.58894 / 61.04 | element 3, patent surface 12 |
| 5 | -27.84 | 0.8 | 1.7495 / 35 | element 4, patent surface 11 |
| 6 | 110 | 15.2 | air | patent surface 10 |
| 7 | 27 | 1 | 1.74443 / 49.4 | element 5, patent surface 9 |
| 8 | 5.03 | 7.8 | air | patent surface 8 |
| 9 | -5.72 | 0.8 | 1.74443 / 49.4 | element 6, patent surface 7 |
| 10 | 8 | 2.4 | 1.76182 / 26.5 | element 7, patent surface 6 |
| 11 | -27 | 8.8 | air | patent surface 5 |
| 12 | -24 | 1.7 | 1.62004 / 36.3 | element 8, patent surface 4 |
| 13 | -17 | 0.2 | air | patent surface 3 |
| 14 | -74 | 2.9 | 1.713 / 53.9 | element 9, patent surface 2 |
| 15 | -16.3 | 2 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108.677 | mm | 0.435 | printed | table or the text next to it |

## Printed but not compared

- Distance of 2 after the last surface: the paraxial focus is at -106.68. The specimen of the patent
  need not be in the focal plane, because the image can be at a finite distance, and rays far from
  the axis can focus at another place.
- Magnification 1: not a property of the lens alone, because it depends on the tube length or tube
  lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.03 gives an RMS wavefront error of 0.005
  waves on the axis, at the best focus, with the specimen at the printed working distance and the
  image at a finite distance. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 9, at a magnification of 1,
  and the light is traced backwards here.
