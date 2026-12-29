# Microscope objective, 18 elements, 100 mm, NA 0.1

- lens: US12656589B2/example-3
- source: US12656589B2
- example: Example 3
- type: microscope objective
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- numerical_aperture: 0.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Microscope objective lens and
microscope apparatus". It has 18 elements with spherical surfaces only. The focal length is 100 mm,
the numerical aperture on the side of the specimen 0.1. The printed magnification is 2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The focal length of a lens group that ends inside glass is 1 / power, as in the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 20.
- Field: image heights up to 6.43.
- Image plane: the last thickness is calculated, the paraxial focus. The specimen can be at another
  distance, because of the cover glass, the immersion or an image at a finite distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.197 | 3.188 | 1.762 / 26.52 | element 1, patent surface 34 |
| 2 | 14867 | 0.1 | air | patent surface 33 |
| 3 | 17.827 | 3.682 | 1.434 / 95.25 | element 2, patent surface 32 |
| 4 | -91.448 | 0.8 | 1.738 / 32.33 | element 3, patent surface 31 |
| 5 | 8.016 | 4.852 | 1.434 / 95.25 | element 4, patent surface 30 |
| 6 | 125.539 | 0.1 | air | patent surface 29 |
| 7 | 8.784 | 3.279 | 1.498 / 82.57 | element 5, patent surface 28 |
| 8 | 25.301 | 1.488 | 1.738 / 32.33 | element 6, patent surface 27 |
| 9 | 9.461 | 3.626 | air | patent surface 26 |
| 10 | -16.759 | 2.21 | 1.738 / 32.33 | element 7, patent surface 25 |
| 11 | -11.32 | 0.1 | air | patent surface 24 |
| 12 | 3.982 | 3.848 | 1.498 / 82.57 | element 8, patent surface 23 |
| 13 | 2.077 | 2.986 | air | patent surface 22 |
| 14 | -2.404 | 2.878 | 1.883 / 40.76 | element 9, patent surface 21 |
| 15 | -3.751 | 0.1 | air | patent surface 20 |
| 16 | 94.513 | 1.371 | 1.498 / 82.57 | element 10, patent surface 19 |
| 17 | -7.302 | 0.1 | air | patent surface 18 |
| 18 | 8.6 | 1.49 | 1.498 / 82.57 | element 11, patent surface 17 |
| 19 | -23.958 | 0.1 | air | patent surface 16 |
| 20 | 4.451 | 1.564 | 1.569 / 71.34 | element 12, patent surface 15 |
| 21 | 14.658 | 0.1 | air | patent surface 14 |
| 22 | 2.621 | 1.486 | 1.883 / 40.76 | element 13, patent surface 13 |
| 23 | 2.801 | 2.299 | air | patent surface 12 |
| 24 | -1.942 | 1.73 | 1.883 / 40.76 | element 14, patent surface 11 |
| 25 | -2.793 | 0.1 | air | patent surface 10 |
| 26 | 85.753 | 2.321 | 1.498 / 82.57 | element 15, patent surface 9 |
| 27 | -8.391 | 9.171 | air | patent surface 8 |
| 28 | -51.391 | 1.773 | 1.861 / 37.1 | element 16, patent surface 7 |
| 29 | -19.374 | 0.1 | air | patent surface 6 |
| 30 | 24.265 | 3.053 | 1.861 / 37.1 | element 17, patent surface 5 |
| 31 | -26.964 | 1.284 | air | patent surface 4 |
| 32 | -16.5 | 1 | 1.755 / 27.51 | element 18, patent surface 3 |
| 33 | infinity | 3.391 | air | patent surface 2 |
| 34 | infinity | -0.3078 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -100 | mm | 0.4 | printed | table or the text next to it |
| fg1 | focal length of lens group 1 of the patent, surfaces 16 to 32 |  | -69.007 | mm | 0.552 | printed | text or table, f1 or fG1 |
| fg2 | focal length of lens group 2 of the patent, surfaces 1 to 15 |  | 35.307 | mm | 0.282 | printed | text or table, f2 or fG2 |

## Printed but not compared

- Working distance 3.391 and magnification 2: not a property of the lens alone, because it depends
  on the tube length or tube lens, or on the cover glass and the immersion.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- A separate ray trace of the table at numerical aperture 0.1 gives an RMS wavefront error of 0.008
  waves on the axis, at the best focus. This is a check of the reading, not a printed value.
- Field: the plots of the patent are labelled up to this height on the specimen.
