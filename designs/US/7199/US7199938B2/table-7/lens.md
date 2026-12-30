# Microscope objective, 14 elements, 1.21 mm, NA 1.45

- lens: US7199938B2/table-7
- source: US7199938B2
- example: Table 7
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.21
- numerical_aperture: 1.45
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Corporation from the patent "Immersion objective lens system for
microscope". It has 14 elements with spherical surfaces only. The focal length is 1.21 mm, the
numerical aperture on the side of the specimen 1.45. A correction collar moves lenses inside the
objective to suit the thickness of the cover glass. The table gives 3 settings. It is an immersion
objective. The liquid is not in the lens table here.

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
- Field: image heights up to 0.0737.
- Image plane: the last thickness is calculated, the paraxial focus at position 2.

| position | focal length | d9 | d12 |
|---|---|---|---|
| 1 | not given | 0.58515 | 0.54485 |
| 2 | 1.21 | 0.7 | 0.43 |
| 3 | not given | 0.81577 | 0.31423 |

The spaces d change between the positions. Their numbers are those of the patent.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.193 | 2.616 | 1.673 / 38.15 | element 1, patent surface 21 |
| 2 | -7.7916 | 3.696 | 1.51633 / 64.14 | element 2, patent surface 20 |
| 3 | 1.485 | 2.8153 | air | patent surface 19 |
| 4 | -1.8523 | 1 | 1.63775 / 42.41 | element 3, patent surface 18 |
| 5 | 4.6361 | 4.9786 | 1.497 / 81.14 | element 4, patent surface 17 |
| 6 | -4.323 | 1.0221 | air | patent surface 16 |
| 7 | -26.999 | 1.4051 | 1.63775 / 42.41 | element 5, patent surface 15 |
| 8 | 9.591 | 5.1007 | 1.497 / 81.14 | element 6, patent surface 14 |
| 9 | -7.2943 | d12 | air | patent surface 13 |
| 10 | 24.3361 | 1.4979 | 1.755 / 52.32 | element 7, patent surface 12 |
| 11 | 6.2339 | 3.9663 | 1.43875 / 94.93 | element 8, patent surface 11 |
| 12 | -22.6623 | d9 | air | patent surface 10 |
| 13 | 10.309 | 4.6473 | 1.43875 / 94.93 | element 9, patent surface 9 |
| 14 | -7.7262 | 1.4689 | 1.755 / 52.32 | element 10, patent surface 8 |
| 15 | 13.1802 | 4.6167 | 1.43875 / 94.93 | element 11, patent surface 7 |
| 16 | -7.6764 | 0.6799 | air | patent surface 6 |
| 17 | 5.192 | 3.5392 | 1.497 / 81.14 | element 12, patent surface 5 |
| 18 | 31.9155 | 0.4532 | air | patent surface 4 |
| 19 | 1.762 | 1.69 | 1.7725 / 49.6 | element 13, patent surface 3 |
| 20 | 1.609 | 0.6 | 1.51633 / 64.14 | element 14, patent surface 2 |
| 21 | infinity | 0.19788 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 1.21 | mm | 0.0051 | printed | text before the table: f = 1.21 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed. A thickness
  of 0.9 instead of 0.6 on surface 20 would make it as sharp as the other lenses of the patent.
- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 2, the setting for the usual glass.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of
  149.25, and the light is traced backwards here.
