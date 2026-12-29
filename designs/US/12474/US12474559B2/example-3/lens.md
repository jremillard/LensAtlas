# Microscope objective, 16 elements, 10 mm, NA 1

- lens: US12474559B2/example-3
- source: US12474559B2
- example: Example 3
- type: microscope objective
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10
- numerical_aperture: 1
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Objective lens, optical system, and
microscope". It has 16 elements with spherical surfaces only. The focal length is 10 mm, the
numerical aperture on the side of the specimen 1. A correction collar moves lenses inside the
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
- Field: image heights up to 0.625.
- Image plane: the last thickness is calculated, the paraxial focus at position 2. It is the focus
  in air, without a cover glass, which the table does not have.

| position | focal length | cover glass | d16 |
|---|---|---|---|
| 1 | not given | 0.11 | 1.75 |
| 2 | 10 | 0.17 | 1.8 |
| 3 | not given | 0.23 | 1.851 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass is
printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.0332 | 4.5 | 1.90265 / 35.73 | element 1, patent surface 25 |
| 2 | 73.7506 | 2 | 1.517417 / 52.43 | element 2, patent surface 24 |
| 3 | 10.3253 | 8.8 | air | patent surface 23 |
| 4 | -12.1997 | 1.5 | 1.673 / 38.15 | element 3, patent surface 22 |
| 5 | -68.9365 | 4.3 | 1.49782 / 82.57 | element 4, patent surface 21 |
| 6 | -13.0672 | 0.2 | air | patent surface 20 |
| 7 | 42.7005 | 5.3 | 1.433852 / 95.25 | element 5, patent surface 19 |
| 8 | -12.5824 | 1 | 1.816 / 46.62 | element 6, patent surface 18 |
| 9 | -200 | d16 | air | patent surface 17 |
| 10 | 94.0194 | 2.3 | 1.456 / 91.36 | element 7, patent surface 16 |
| 11 | -73.2814 | 0.2 | air | patent surface 15 |
| 12 | 44.6855 | 5.5 | 1.43425 / 95.02 | element 8, patent surface 14 |
| 13 | -15.8237 | 1.2 | 1.552981 / 55.07 | element 9, patent surface 13 |
| 14 | 27.2959 | 5 | 1.49782 / 82.57 | element 10, patent surface 12 |
| 15 | -28.123 | 0.2 | air | patent surface 11 |
| 16 | 14076.0352 | 1 | 1.552981 / 55.07 | element 11, patent surface 10 |
| 17 | 20.2957 | 5.15 | 1.49782 / 82.57 | element 12, patent surface 9 |
| 18 | -32.7855 | 0.2 | air | patent surface 8 |
| 19 | 16.2567 | 3.6 | 1.56907 / 71.31 | element 13, patent surface 7 |
| 20 | 139.9761 | 0.2 | air | patent surface 6 |
| 21 | 9.2937 | 3 | 1.49782 / 82.57 | element 14, patent surface 5 |
| 22 | 15.7704 | 0.2 | air | patent surface 4 |
| 23 | 6.6973 | 5.1 | 2.07141 / 31.51 | element 15, patent surface 3 |
| 24 | 1.6917 | 0.8 | 1.458504 / 67.85 | element 16, patent surface 2 |
| 25 | infinity | 0.68135 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 10 | mm | 0.04 | printed | text before the table: f = 10 |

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
  20, and the light is traced backwards here.
