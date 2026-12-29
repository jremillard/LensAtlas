# Microscope objective, 15 elements, 5 mm, NA 1.25

- lens: US12474559B2/table-4
- source: US12474559B2
- example: Table 4
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5
- numerical_aperture: 1.25
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Objective lens, optical system, and
microscope". It has 15 elements with spherical surfaces only. The focal length is 5 mm, the
numerical aperture on the side of the specimen 1.25. A correction collar moves lenses inside the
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
- Field: image heights up to 0.3125.
- Image plane: the last thickness is calculated, the paraxial focus at position 2. It is the focus
  in air, without a cover glass, which the table does not have.

| position | focal length | cover glass | d14 |
|---|---|---|---|
| 1 | not given | 0.13 | 0.81 |
| 2 | 5 | 0.17 | 0.41 |
| 3 | not given | 0.19 | 0.2 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass is
printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.034 | 3.55 | 1.834 / 37.18 | element 1, patent surface 23 |
| 2 | 2114.1228 | 1.47 | 1.59349 / 67.02 | element 2, patent surface 22 |
| 3 | 6.2365 | 5.06 | air | patent surface 21 |
| 4 | -6.4885 | 7.98 | 1.76684 / 46.78 | element 3, patent surface 20 |
| 5 | 214.1266 | 5.33 | 1.456 / 91.36 | element 4, patent surface 19 |
| 6 | -9.8794 | 0.2 | air | patent surface 18 |
| 7 | -25.4598 | 1 | 1.73211 / 46.18 | element 5, patent surface 17 |
| 8 | 33.5297 | 4.69 | 1.43385 / 95.25 | element 6, patent surface 16 |
| 9 | -18.2759 | d14 | air | patent surface 15 |
| 10 | 21.8423 | 7.91 | 1.433852 / 95.25 | element 7, patent surface 14 |
| 11 | -13.4781 | 1 | 1.73211 / 46.18 | element 8, patent surface 13 |
| 12 | -41.1338 | 0.2 | air | patent surface 12 |
| 13 | 15 | 7.94 | 1.433852 / 95.25 | element 9, patent surface 11 |
| 14 | -26.6111 | 1 | 1.673 / 38.15 | element 10, patent surface 10 |
| 15 | 541.5427 | 0.2 | air | patent surface 9 |
| 16 | 13.4399 | 6.08 | 1.456 / 91.36 | element 11, patent surface 8 |
| 17 | -30.4248 | 1.03 | 1.61266 / 44.46 | element 12, patent surface 7 |
| 18 | 191.2221 | 0.2 | air | patent surface 6 |
| 19 | 6.9675 | 2.88 | 1.673 / 38.15 | element 13, patent surface 5 |
| 20 | 7.9258 | 0.2 | air | patent surface 4 |
| 21 | 4.8286 | 4.5 | 2.07141 / 31.51 | element 14, patent surface 3 |
| 22 | 1.7124 | 0.39 | 1.458504 / 67.85 | element 15, patent surface 2 |
| 23 | infinity | 0.33945 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 5 | mm | 0.02 | printed | text before the table: f = 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 2, the setting for the usual glass.
- The patent has silicone oil (1.404074 / 51.96) and a cover glass (1.52439 / 54.3) between the last
  surface and the specimen. They are not part of the lens table, so the last thickness is the focus
  in air.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 12.5, at a magnification of
  40, and the light is traced backwards here.
