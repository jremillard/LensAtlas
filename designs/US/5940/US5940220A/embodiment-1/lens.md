# Microscope objective, 13 elements, 3.33 mm, NA 0.7

- lens: US5940220A/embodiment-1
- source: US5940220A
- example: Embodiment 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Microscope objective lens with variable
correction of aberrations imparted by transparent body between the specimen and the objective lens".
It has 13 elements with spherical surfaces only. The focal length is 3.33 mm, the numerical aperture
on the side of the specimen 0.7. A correction collar moves lenses inside the objective to suit the
thickness of the cover glass. The table gives 3 settings.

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
- Field: image heights up to 0.1833.
- Image plane: the last thickness is calculated, the paraxial focus at position 2. It is the focus
  in air, without a cover glass, which the table does not have.

| position | focal length | cover glass | d11 | d15 |
|---|---|---|---|---|
| 1 | not given | 0.5 | 0.7 | 22 |
| 2 | 3.33 | 1 | 2.7 | 20 |
| 3 | not given | 1.5 | 5.3 | 17.4 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass is
printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.618 | 1 | 1.5186 / 69.98 | element 1, patent surface 19 |
| 2 | 7.989 | 1.8 | 1.6727 / 32.17 | element 2, patent surface 18 |
| 3 | -32.962 | 1 | 1.58913 / 61.09 | element 3, patent surface 17 |
| 4 | 22.637 | d15 | air | patent surface 16 |
| 5 | 30.112 | 3.5 | 1.43388 / 95.57 | element 4, patent surface 15 |
| 6 | -9.87 | 1.2 | 1.713 / 53.93 | element 5, patent surface 14 |
| 7 | 14.212 | 3.2 | 1.56384 / 60.69 | element 6, patent surface 13 |
| 8 | -25.445 | d11 | air | patent surface 12 |
| 9 | 38.111 | 3.7 | 1.43388 / 95.57 | element 7, patent surface 11 |
| 10 | -14.602 | 1.2 | 1.60342 / 38.03 | element 8, patent surface 10 |
| 11 | 26.068 | 3.3 | 1.49782 / 82.52 | element 9, patent surface 9 |
| 12 | -32.474 | 0.2 | air | patent surface 8 |
| 13 | 18.834 | 1.3 | 1.52682 / 51.35 | element 10, patent surface 7 |
| 14 | 10.136 | 5 | 1.49782 / 82.52 | element 11, patent surface 6 |
| 15 | -63.019 | 0.2 | air | patent surface 5 |
| 16 | 11.54 | 2.9 | 1.49782 / 82.52 | element 12, patent surface 4 |
| 17 | 38.885 | 0.2 | air | patent surface 3 |
| 18 | 7.107 | 6 | 1.713 / 53.93 | element 13, patent surface 2 |
| 19 | 7.604 | 3.087 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 3.33 | mm | 0.0133 | printed | text before the table: f = 3.33 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 2, the setting for the usual glass.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 11, at a magnification of 60,
  and the light is traced backwards here.
