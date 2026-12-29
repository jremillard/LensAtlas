# Microscope objective, 13 elements, 4.5 mm, NA 1

- lens: US5502596A/example-3
- source: US5502596A
- example: Example 3
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- numerical_aperture: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Immersion microscope
objective". It has 13 elements with spherical surfaces only. The focal length is 4.5 mm, the
numerical aperture on the side of the specimen 1. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.
- Field: image heights up to 0.25.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.2093 | 4.2 | 1.726 / 53.56 | element 1, patent surface 20 |
| 2 | -24.9475 | 1 | 1.51633 / 64.15 | element 2, patent surface 19 |
| 3 | 4.8304 | 5.6084 | air | patent surface 18 |
| 4 | -3.5017 | 2.29 | 1.52944 / 51.72 | element 3, patent surface 17 |
| 5 | 19.6935 | 6.4306 | 1.56907 / 71.3 | element 4, patent surface 16 |
| 6 | -7.2541 | 0.4 | air | patent surface 15 |
| 7 | -12.1356 | 1 | 1.52944 / 51.72 | element 5, patent surface 14 |
| 8 | 8.4245 | 5.7 | 1.43875 / 94.97 | element 6, patent surface 13 |
| 9 | -10.3432 | 0.2 | air | patent surface 12 |
| 10 | 22.3301 | 1.7 | 1.6134 / 43.84 | element 7, patent surface 11 |
| 11 | 11.3256 | 6.3 | 1.43875 / 94.97 | element 8, patent surface 10 |
| 12 | -9.4123 | 1 | 1.6134 / 43.84 | element 9, patent surface 9 |
| 13 | -67.0214 | 0.2 | air | patent surface 8 |
| 14 | 9.9807 | 3.5 | 1.497 / 81.1 | element 10, patent surface 7 |
| 15 | 182.1012 | 0.334 | air | patent surface 6 |
| 16 | 6.001 | 3 | 1.56907 / 71.3 | element 11, patent surface 5 |
| 17 | 13.6805 | 0.1756 | air | patent surface 4 |
| 18 | 3.58 | 3.2 | 1.7865 / 50 | element 12, patent surface 3 |
| 19 | 0.9827 | 0.8 | 1.51633 / 64.15 | element 13, patent surface 2 |
| 20 | infinity | 0.1553 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 21 | infinity | 0.17 | 1.523 / 58.7 | cover glass, assumed, see Notes, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | text: "In each Example, the focal length f is 4.5" |

## Printed but not compared

- Working distance 0.1553: not a property of the lens alone, because it depends on the tube length
  or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no cover glass. It is added here, 0.17 mm thick with an index of 1.523, because only
  with it the focus is at the printed working distance. No expected value depends on it.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 10, at a magnification of 40,
  and the light is traced backwards here.
