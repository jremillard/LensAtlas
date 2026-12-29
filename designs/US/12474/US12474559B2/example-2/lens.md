# Microscope objective, 15 elements, 8 mm, NA 1.1

- lens: US12474559B2/example-2
- source: US12474559B2
- example: Example 2
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8
- numerical_aperture: 1.1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Objective lens, optical system, and
microscope". It has 15 elements with spherical surfaces only. The focal length is 8 mm, the
numerical aperture on the side of the specimen 1.1. A correction collar moves lenses inside the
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
- Field: image heights up to 0.5.
- Image plane: the last thickness is calculated, the paraxial focus at position 2. It is the focus
  in air, without a cover glass, which the table does not have.

| position | focal length | cover glass | d14 |
|---|---|---|---|
| 1 | not given | 0.11 | 1.2 |
| 2 | 8 | 0.17 | 1.3 |
| 3 | not given | 0.23 | 1.41 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass is
printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.0939 | 3.6 | 1.90265 / 35.73 | element 1, patent surface 23 |
| 2 | 33.2658 | 3.9 | 1.48749 / 70.31 | element 2, patent surface 22 |
| 3 | 8.4881 | 7.2 | air | patent surface 21 |
| 4 | -11.0936 | 2 | 1.73211 / 46.18 | element 3, patent surface 20 |
| 5 | 51.7642 | 4.95 | 1.49782 / 82.57 | element 4, patent surface 19 |
| 6 | -11.6946 | 0.2 | air | patent surface 18 |
| 7 | 35.3961 | 5.4 | 1.433852 / 95.25 | element 5, patent surface 17 |
| 8 | -12.1897 | 1.1 | 1.83481 / 42.73 | element 6, patent surface 16 |
| 9 | -64.1476 | d14 | air | patent surface 15 |
| 10 | 28.4525 | 6.4 | 1.43425 / 95.02 | element 7, patent surface 14 |
| 11 | -15.2502 | 1.2 | 1.552981 / 55.07 | element 8, patent surface 13 |
| 12 | 23.2638 | 5.7 | 1.49782 / 82.57 | element 9, patent surface 12 |
| 13 | -28.6744 | 0.3 | air | patent surface 11 |
| 14 | 36.7883 | 1.1 | 1.6968 / 55.52 | element 10, patent surface 10 |
| 15 | 16.9703 | 6 | 1.433852 / 95.25 | element 11, patent surface 9 |
| 16 | -31.67 | 0.2 | air | patent surface 8 |
| 17 | 14.366 | 4.2 | 1.49782 / 82.57 | element 12, patent surface 7 |
| 18 | 238.8473 | 0.2 | air | patent surface 6 |
| 19 | 7.5676 | 3.5 | 1.59319 / 67.9 | element 13, patent surface 5 |
| 20 | 12.0414 | 0.2 | air | patent surface 4 |
| 21 | 5.2189 | 3.75 | 2.16121 / 25.83 | element 14, patent surface 3 |
| 22 | 1.4415 | 0.8 | 1.458504 / 67.85 | element 15, patent surface 2 |
| 23 | infinity | 0.53892 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 8 | mm | 0.032 | printed | text before the table: f = 8 |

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
  25, and the light is traced backwards here.
