# Microscope objective, 17 elements, 1.8 mm, NA 1.35

- lens: US10042152B2/example-2
- source: US10042152B2
- example: Example 2
- type: microscope objective
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.8
- numerical_aperture: 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Immersion microscope objective and
microscope using the same". It has 17 elements with spherical surfaces only. The focal length is 1.8
mm, the numerical aperture on the side of the specimen 1.35. A correction collar moves lenses inside
the objective to suit the thickness of the cover glass. The table gives 3 settings. It is an
immersion objective. The liquid is not in the lens table here.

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
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: image heights up to 0.11.
- Specimen: at the last surface, where the paraxial focus is.

| position | focal length | d1 | d2 | d13 | d16 |
|---|---|---|---|---|---|
| 1 | not given | 0.13 | 0.2407 | 0.341 | 0.9678 |
| 2 | 1.8 | 0.17 | 0.217 | 0.811 | 0.4978 |
| 3 | not given | 0.19 | 0.2056 | 1.061 | 0.2478 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9005 | 2.985 | 1.738 / 32.26 | element 1, patent surface 28 |
| 2 | -146.0111 | 1.3103 | 1.61336 / 44.49 | element 2, patent surface 27 |
| 3 | 5.2486 | 2.8414 | air | patent surface 26 |
| 4 | -8.2481 | 0.6391 | 1.6134 / 44.27 | element 3, patent surface 25 |
| 5 | 3.9518 | 1.5639 | air | patent surface 24 |
| 6 | -2.5854 | 1.4271 | 1.63775 / 42.41 | element 4, patent surface 23 |
| 7 | 9.2067 | 2.4908 | 1.497 / 81.54 | element 5, patent surface 22 |
| 8 | -6.4042 | 0.6936 | air | patent surface 21 |
| 9 | 61.9312 | 0.8 | 1.51633 / 64.14 | element 6, patent surface 20 |
| 10 | 8.4216 | 5.1463 | 1.43875 / 94.93 | element 7, patent surface 19 |
| 11 | -5.7485 | 1 | 1.63775 / 42.41 | element 8, patent surface 18 |
| 12 | -9.5298 | d16 | air | patent surface 17 |
| 13 | 25.8615 | 5.4946 | 1.43875 / 94.93 | element 9, patent surface 16 |
| 14 | -7.4207 | 1 | 1.63775 / 42.41 | element 10, patent surface 15 |
| 15 | -19.2142 | d13 | air | patent surface 14 |
| 16 | 10.4332 | 4.4572 | 1.43875 / 94.93 | element 11, patent surface 13 |
| 17 | -175.8765 | 1.1 | 1.63775 / 42.41 | element 12, patent surface 12 |
| 18 | 7.4591 | 6.1582 | 1.43875 / 94.93 | element 13, patent surface 11 |
| 19 | -29.5466 | 0.15 | air | patent surface 10 |
| 20 | 10.7389 | 2.6771 | 1.59522 / 67.74 | element 14, patent surface 9 |
| 21 | 146.1257 | 0.15 | air | patent surface 8 |
| 22 | 5.0869 | 1.7838 | 1.741 / 52.64 | element 15, patent surface 7 |
| 23 | 5.5538 | 0.15 | air | patent surface 6 |
| 24 | 3.2933 | 2.9351 | 1.883 / 40.76 | element 16, patent surface 5 |
| 25 | 3.32 | 0.7101 | 1.45852 / 67.83 | element 17, patent surface 4 |
| 26 | infinity | d2 | 1.40409 / 51.9 | patent surface 3 |
| 27 | infinity | d1 | 1.521 / 56.02 | patent surface 2 |
| 28 | infinity | 0 | air | patent surface 1, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 1.8 | mm | 0.051 | printed | text before the table: f = 1.8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 2, the setting for the usual glass.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the patent prints a field number of 22 and a magnification of 100.
