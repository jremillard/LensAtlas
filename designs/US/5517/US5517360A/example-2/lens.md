# Microscope objective, 14 elements, 3 mm, NA 1.4

- lens: US5517360A/example-2
- source: US5517360A
- example: Example 2
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Immersion microscope
objective". It has 14 elements with spherical surfaces only. The focal length is 3 mm, the numerical
aperture on the side of the specimen 1.4. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 8.4.
- Field: image heights up to 0.15.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.5494 | 6.7611 | 1.80518 / 25.43 | element 1, patent surface 21 |
| 2 | infinity | 2.0626 | 1.74 / 31.71 | element 2, patent surface 20 |
| 3 | 3.3876 | 3.2 | air | patent surface 19 |
| 4 | -3.0966 | 1 | 1.6445 / 40.82 | element 3, patent surface 18 |
| 5 | 7.8434 | 5.7117 | 1.618 / 63.38 | element 4, patent surface 17 |
| 6 | -7.3814 | 0.15 | air | patent surface 16 |
| 7 | -676.3617 | 3.1 | 1.43875 / 94.97 | element 5, patent surface 15 |
| 8 | -9.6642 | 0.3 | air | patent surface 14 |
| 9 | 39.1279 | 1.1 | 1.74 / 31.71 | element 6, patent surface 13 |
| 10 | 14.2468 | 6.5 | 1.43875 / 94.97 | element 7, patent surface 12 |
| 11 | -6.6345 | 1 | 1.6765 / 37.54 | element 8, patent surface 11 |
| 12 | -23.3833 | 0.15 | air | patent surface 10 |
| 13 | 17.78 | 4.4 | 1.43875 / 94.97 | element 9, patent surface 9 |
| 14 | -14.171 | 1 | 1.6134 / 43.84 | element 10, patent surface 8 |
| 15 | 11.1093 | 5.3 | 1.497 / 81.61 | element 11, patent surface 7 |
| 16 | -11.2374 | 0.3 | air | patent surface 6 |
| 17 | 10.369 | 2.1703 | 1.56907 / 71.3 | element 12, patent surface 5 |
| 18 | 52.2796 | 0.1 | air | patent surface 4 |
| 19 | 3.2023 | 3.84 | 1.883 / 40.78 | element 13, patent surface 3 |
| 20 | 1.6667 | 0.6 | 1.51633 / 64.15 | element 14, patent surface 2 |
| 21 | infinity | 0.14 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 22 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 9, at a magnification of 60,
  and the light is traced backwards here.
