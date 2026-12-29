# Microscope objective, 16 elements, 1.801 mm, NA 1.5

- lens: US10859808B2/objective-2
- source: US10859808B2
- example: Objective 2
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.801
- numerical_aperture: 1.5
- wavelength_um: 0.5461
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Microscope objective". It has 16
elements with spherical surfaces only. The focal length is 1.801 mm, the numerical aperture on the
side of the specimen 1.5. The printed magnification is 99.9363. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.403.
- Field: image heights up to 0.11.
- Specimen: at the last surface, where the paraxial focus is.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3096 | 2.0535 | 1.7434 / 32.33 | element 1, patent surface 27 |
| 2 | 27.4049 | 2.7905 | air | patent surface 26 |
| 3 | 27.4646 | 1 | 1.64132 / 42.41 | element 2, patent surface 25 |
| 4 | 2.3655 | 1.85 | air | patent surface 24 |
| 5 | -2.3215 | 3.345 | 1.75844 / 52.32 | element 3, patent surface 23 |
| 6 | 11.9358 | 3.6315 | 1.57098 / 71.3 | element 4, patent surface 22 |
| 7 | -5.6427 | 0.3011 | air | patent surface 21 |
| 8 | -96.9574 | 0.7538 | 1.64132 / 42.41 | element 5, patent surface 20 |
| 9 | 16.2616 | 3.3501 | 1.57098 / 71.3 | element 6, patent surface 19 |
| 10 | -10.5679 | 0.7908 | air | patent surface 18 |
| 11 | 27.4437 | 0.7498 | 1.64132 / 42.41 | element 7, patent surface 17 |
| 12 | 6.6855 | 5.4967 | 1.43986 / 94.66 | element 8, patent surface 16 |
| 13 | -10.0791 | 0.7498 | 1.75844 / 52.32 | element 9, patent surface 15 |
| 14 | -428 | 0.15 | air | patent surface 14 |
| 15 | 9.8247 | 4.2998 | 1.43986 / 94.66 | element 10, patent surface 13 |
| 16 | -47.9219 | 0.7748 | 1.64132 / 42.41 | element 11, patent surface 12 |
| 17 | 7.6295 | 7.5482 | 1.43986 / 94.66 | element 12, patent surface 11 |
| 18 | -12.5378 | 0.15 | air | patent surface 10 |
| 19 | 14.0837 | 2 | 1.57098 / 71.3 | element 13, patent surface 9 |
| 20 | 43.0779 | 0.15 | air | patent surface 8 |
| 21 | 7.384 | 3.0999 | 1.57098 / 71.3 | element 14, patent surface 7 |
| 22 | 21.5029 | 0.2246 | air | patent surface 6 |
| 23 | 2.8484 | 3.1179 | 1.75844 / 52.32 | element 15, patent surface 5 |
| 24 | 3.3979 | 0.73 | 1.52033 / 58.9 | element 16, patent surface 4 |
| 25 | infinity | 0.15 | 1.51793 / 41 | patent surface 3 |
| 26 | infinity | 0.17 | 1.52626 / 54.41 | patent surface 2 |
| 27 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.801 | mm | 0.0072 | printed | printed magnification 99.9363, with a tube lens of f = 179.99 mm, which the patent names |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 1.5 gives an RMS wavefront error of 0.004
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of
  100, and the light is traced backwards here.
