# Microscope objective, 14 elements, 2.824 mm, NA 1.15

- lens: US5530590A/embodiment-2
- source: US5530590A
- example: Embodiment 2
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.824
- numerical_aperture: 1.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Liquid-immersion type objective
lens system for microscopes". It has 14 elements with spherical surfaces only. The focal length is
2.824 mm, the numerical aperture on the side of the specimen 1.15. A correction collar moves lenses
inside the objective to suit the thickness of the cover glass. The table gives 3 settings. It is an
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
- Field: image heights up to 0.175.
- Image plane: the last thickness is calculated, the paraxial focus at position 2. It is the focus
  in air, without a cover glass, which the table does not have.

| position | focal length | cover glass | working distance | d5 | d15 |
|---|---|---|---|---|---|
| 1 | not given | 0.15 | 0.288 | 0.65 | 0.41 |
| 2 | 2.824 | 0.175 | 0.27 | 0.53 | 0.53 |
| 3 | not given | 0.2 | 0.252 | 0.406 | 0.654 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass
and the working distance are printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.7268 | 3.9834 | 1.61293 / 37 | element 1, patent surface 21 |
| 2 | -61.3605 | 2.6818 | 1.52944 / 51.72 | element 2, patent surface 20 |
| 3 | 3.0618 | 1.6302 | air | patent surface 19 |
| 4 | -3.3067 | 2.7028 | 1.53375 / 55.52 | element 3, patent surface 18 |
| 5 | 5.5518 | 4.5 | 1.456 / 90.31 | element 4, patent surface 17 |
| 6 | -5.8711 | d15 | air | patent surface 16 |
| 7 | -62.6424 | 1.1 | 1.6134 / 43.84 | element 5, patent surface 15 |
| 8 | 7.5754 | 5.7 | 1.43875 / 94.97 | element 6, patent surface 14 |
| 9 | -5.3285 | 1.3 | 1.755 / 52.33 | element 7, patent surface 13 |
| 10 | -17.1556 | 0.3 | air | patent surface 12 |
| 11 | 2102.5954 | 3.86 | 1.497 / 81.61 | element 8, patent surface 11 |
| 12 | -9.5172 | 0.3 | air | patent surface 10 |
| 13 | 9.8803 | 5.39 | 1.497 / 81.61 | element 9, patent surface 9 |
| 14 | -16.5142 | 1.3 | 1.6968 / 56.49 | element 10, patent surface 8 |
| 15 | 7.08 | 4.28 | 1.43875 / 94.97 | element 11, patent surface 7 |
| 16 | -18.716 | d5 | air | patent surface 6 |
| 17 | 6.5066 | 2.54 | 1.56907 / 71.3 | element 12, patent surface 5 |
| 18 | 17.8722 | 0.2 | air | patent surface 4 |
| 19 | 3.3272 | 3.8518 | 1.755 / 52.33 | element 13, patent surface 3 |
| 20 | 1.2997 | 0.355 | 1.51633 / 64.15 | element 14, patent surface 2 |
| 21 | infinity | 0.27052 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 2.824 | mm | 0.0113 | printed | text before the table: f = 2.824 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 2, the setting for the usual glass.
- The patent has water (1.33304 / 55.79) and a cover glass (1.521 / 56.02) between the last surface
  and the specimen. They are not part of the lens table, so the last thickness is the focus in air.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- The patent prints an image height of 10.5. It belongs to a tube lens that is not in this table.
  With its magnification of 60 the field on the specimen has a radius of 0.175 mm.
