# Microscope objective, 17 elements, 1.8 mm, NA 1.35

- lens: US10042152B2/example-3
- source: US10042152B2
- example: Example 3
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
| 1 | not given | 0.13 | 0.2321 | 0.4197 | 1.0495 |
| 2 | 1.8 | 0.17 | 0.203 | 0.9297 | 0.5395 |
| 3 | not given | 0.19 | 0.1884 | 1.1797 | 0.2895 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.1821 | 1.8568 | 1.738 / 32.26 | element 1, patent surface 28 |
| 2 | 11.9643 | 0.7233 | 1.61336 / 44.49 | element 2, patent surface 27 |
| 3 | 6.6909 | 4.0078 | air | patent surface 26 |
| 4 | -15.1148 | 0.7 | 1.7725 / 49.6 | element 3, patent surface 25 |
| 5 | 3.1219 | 1.9348 | air | patent surface 24 |
| 6 | -2.0303 | 1.6444 | 1.63775 / 42.41 | element 4, patent surface 23 |
| 7 | 15.3963 | 2.5288 | 1.497 / 81.54 | element 5, patent surface 22 |
| 8 | -4.689 | 0.1064 | air | patent surface 21 |
| 9 | 24.6607 | 0.8 | 1.61336 / 44.49 | element 6, patent surface 20 |
| 10 | 9.4171 | 4.967 | 1.43875 / 94.93 | element 7, patent surface 19 |
| 11 | -5.9431 | 1 | 1.63775 / 42.41 | element 8, patent surface 18 |
| 12 | -9.0865 | d16 | air | patent surface 17 |
| 13 | 22.6935 | 5.735 | 1.43875 / 94.93 | element 9, patent surface 16 |
| 14 | -7.6694 | 1.001 | 1.63775 / 42.41 | element 10, patent surface 15 |
| 15 | -27.8369 | d13 | air | patent surface 14 |
| 16 | 12.7945 | 4.4661 | 1.43875 / 94.93 | element 11, patent surface 13 |
| 17 | -33.0053 | 1 | 1.63775 / 42.41 | element 12, patent surface 12 |
| 18 | 9.7346 | 6.3765 | 1.43875 / 94.93 | element 13, patent surface 11 |
| 19 | -15.3806 | 0.17 | air | patent surface 10 |
| 20 | 12.8963 | 2.1781 | 1.59522 / 67.74 | element 14, patent surface 9 |
| 21 | 59.0521 | 0.15 | air | patent surface 8 |
| 22 | 7.3992 | 1.7892 | 1.755 / 52.32 | element 15, patent surface 7 |
| 23 | 10.3682 | 0.15 | air | patent surface 6 |
| 24 | 3.8145 | 2.8477 | 1.883 / 40.76 | element 16, patent surface 5 |
| 25 | 5.5 | 1.426 | 1.45852 / 67.83 | element 17, patent surface 4 |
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
