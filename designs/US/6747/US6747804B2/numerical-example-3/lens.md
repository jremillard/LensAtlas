# Microscope objective, 17 elements, 1.8 mm, NA 1.4

- lens: US6747804B2/numerical-example-3
- source: US6747804B2
- example: Numerical example 3
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Objective lens system for
microscope". It has 17 elements with spherical surfaces only. The focal length is 1.8 mm, the
numerical aperture on the side of the specimen 1.4. It is an immersion objective.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.04.
- Field: image heights up to 0.1325.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3179 | 3.1811 | 1.74951 / 35.33 | element 1, patent surface 26 |
| 2 | 41.8846 | 3.9078 | 1.6779 / 55.34 | element 2, patent surface 25 |
| 3 | 2.3836 | 1.8441 | air | patent surface 24 |
| 4 | -2.0026 | 0.8271 | 1.6134 / 43.84 | element 3, patent surface 23 |
| 5 | 79.3151 | 0.8087 | air | patent surface 22 |
| 6 | -13.1075 | 0.9191 | 1.6134 / 43.84 | element 4, patent surface 21 |
| 7 | 25.7035 | 4.01 | 1.497 / 81.54 | element 5, patent surface 20 |
| 8 | -4.5 | 0.1 | air | patent surface 19 |
| 9 | -21.1248 | 0.8 | 1.51633 / 64.15 | element 6, patent surface 18 |
| 10 | 6.7842 | 4.9518 | 1.43875 / 94.99 | element 7, patent surface 17 |
| 11 | -8.7339 | 0.0951 | air | patent surface 16 |
| 12 | 254.561 | 1.1839 | 1.741 / 52.64 | element 8, patent surface 15 |
| 13 | 25.6719 | 4.1862 | 1.43875 / 94.99 | element 9, patent surface 14 |
| 14 | -6.7728 | 1.2952 | 1.741 / 52.64 | element 10, patent surface 13 |
| 15 | -20.7027 | 0.1994 | air | patent surface 12 |
| 16 | 18.3157 | 2.7796 | 1.43875 / 94.99 | element 11, patent surface 11 |
| 17 | -50.2046 | 0.1 | air | patent surface 10 |
| 18 | 10.8485 | 4.799 | 1.43875 / 94.99 | element 12, patent surface 9 |
| 19 | -19.1643 | 1 | 1.741 / 52.64 | element 13, patent surface 8 |
| 20 | 8.4952 | 4.811 | 1.43875 / 94.99 | element 14, patent surface 7 |
| 21 | -12.2913 | 0.1 | air | patent surface 6 |
| 22 | 5.926 | 3.7327 | 1.43875 / 94.99 | element 15, patent surface 5 |
| 23 | 70.9829 | 0.1081 | air | patent surface 4 |
| 24 | 2.4628 | 2.8 | 1.755 / 52.32 | element 16, patent surface 3 |
| 25 | 1.566 | 0.5 | 1.51633 / 64.15 | element 17, patent surface 2 |
| 26 | infinity | 0.15 | 1.51548 / 43.1 | patent surface 1, immersion oil |
| 27 | infinity | 0.17 | 1.521 / 56.02 | cover glass, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 26.5 and a magnification of 100.
