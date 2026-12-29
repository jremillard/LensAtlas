# Microscope objective, 15 elements, 8 mm, NA 1.05

- lens: US12474559B2/example-1
- source: US12474559B2
- example: Example 1
- type: microscope objective
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8
- numerical_aperture: 1.05
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by NIKON CORPORATION from the patent "Objective lens, optical system, and
microscope". It has 15 elements with spherical surfaces only. The focal length is 8 mm, the
numerical aperture on the side of the specimen 1.05. A correction collar moves lenses inside the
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
| 1 | not given | 0.11 | 1.331 |
| 2 | 8 | 0.17 | 1.4 |
| 3 | not given | 0.23 | 1.472 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass is
printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.3821 | 3.75 | 1.85026 / 32.35 | element 1, patent surface 23 |
| 2 | 48.0409 | 1.3 | 1.48749 / 70.31 | element 2, patent surface 22 |
| 3 | 8.1158 | 7.9 | air | patent surface 21 |
| 4 | -10.2318 | 1.9 | 1.73211 / 46.18 | element 3, patent surface 20 |
| 5 | 32.9665 | 5.6 | 1.49782 / 82.57 | element 4, patent surface 19 |
| 6 | -11.3951 | 0.2 | air | patent surface 18 |
| 7 | 65.109 | 4.5 | 1.433852 / 95.25 | element 5, patent surface 17 |
| 8 | -15.3018 | 1 | 1.8 / 29.84 | element 6, patent surface 16 |
| 9 | -170.9939 | d14 | air | patent surface 15 |
| 10 | 26.3871 | 6.7 | 1.43425 / 95.02 | element 7, patent surface 14 |
| 11 | -17.3694 | 1.2 | 1.552981 / 55.07 | element 8, patent surface 13 |
| 12 | 22.0759 | 5.5 | 1.49782 / 82.57 | element 9, patent surface 12 |
| 13 | -46.4149 | 0.2 | air | patent surface 11 |
| 14 | 110.9233 | 4.2 | 1.49782 / 82.57 | element 10, patent surface 10 |
| 15 | -28.0616 | 0.2 | air | patent surface 9 |
| 16 | 18.1464 | 6.3 | 1.433852 / 95.25 | element 11, patent surface 8 |
| 17 | -23.1069 | 1.2 | 1.60311 / 60.69 | element 12, patent surface 7 |
| 18 | 340.9344 | 0.2 | air | patent surface 6 |
| 19 | 9.5255 | 3.7 | 1.65844 / 50.84 | element 13, patent surface 5 |
| 20 | 19.7986 | 0.2 | air | patent surface 4 |
| 21 | 5.8782 | 4.6 | 2.10465 / 26.82 | element 14, patent surface 3 |
| 22 | 1.6917 | 1 | 1.458504 / 67.85 | element 15, patent surface 2 |
| 23 | infinity | 0.82378 | air | patent surface 1, to the paraxial focus |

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
