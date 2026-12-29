# Microscope objective, 14 elements, 2.67 mm, NA 1.2

- lens: US5532878A/embodiment-3
- source: US5532878A
- example: Embodiment 3
- type: microscope objective
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.67
- numerical_aperture: 1.2
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nikon Corporation from the patent "Objective lens system for microscope".
It has 14 elements with spherical surfaces only. The focal length is 2.67 mm, the numerical aperture
on the side of the specimen 1.2. A correction collar moves lenses inside the objective to suit the
thickness of the cover glass. The table gives 3 settings. It is an immersion objective. The liquid
is not in the lens table here.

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
- Field: image heights up to 0.1667.
- Image plane: the last thickness is calculated, the paraxial focus at position 2. It is the focus
  in air, without a cover glass, which the table does not have.

| position | focal length | cover glass | d8 | d15 |
|---|---|---|---|---|
| 1 | not given | 0.15 | 0.4 | 2.05 |
| 2 | 2.67 | 0.17 | 1.7 | 0.75 |
| 3 | not given | 0.18 | 2.05 | 0.4 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass is
printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.338 | 2.1 | 1.6165 / 30.98 | element 1, patent surface 21 |
| 2 | -9.97 | 2.1 | 1.6968 / 55.611 | element 2, patent surface 20 |
| 3 | 4.517 | 2.3 | air | patent surface 19 |
| 4 | -3.497 | 4.076 | 1.52682 / 51.098 | element 3, patent surface 18 |
| 5 | 41.373 | 5.227 | 1.49782 / 82.557 | element 4, patent surface 17 |
| 6 | -7.077 | d15 | air | patent surface 16 |
| 7 | -36.014 | 1 | 1.68893 / 31.079 | element 5, patent surface 15 |
| 8 | 20.881 | 6.3 | 1.43388 / 95.568 | element 6, patent surface 14 |
| 9 | -7.295 | 1.812 | 1.744 / 45.009 | element 7, patent surface 13 |
| 10 | -12.297 | 0.15 | air | patent surface 12 |
| 11 | 19.4 | 5.4 | 1.43388 / 95.568 | element 8, patent surface 11 |
| 12 | -16.678 | 1.2 | 1.52944 / 51.663 | element 9, patent surface 10 |
| 13 | -43 | d8 | air | patent surface 9 |
| 14 | 9.275 | 6.55 | 1.49782 / 82.557 | element 10, patent surface 8 |
| 15 | -18.079 | 0.9 | 1.67163 / 38.913 | element 11, patent surface 7 |
| 16 | 25.581 | 0.1 | air | patent surface 6 |
| 17 | 6.526 | 2.85 | 1.49782 / 82.557 | element 12, patent surface 5 |
| 18 | 14.751 | 0.05 | air | patent surface 4 |
| 19 | 3.249 | 3.166 | 1.90265 / 35.763 | element 13, patent surface 3 |
| 20 | 1.248 | 0.75 | 1.45847 / 67.721 | element 14, patent surface 2 |
| 21 | infinity | 0.23216 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 2.67 | mm | 0.0107 | printed | text before the table: f = 2.67 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 2, the setting for the usual glass.
- The patent has water (1.33306 / 53.98) and a cover glass (1.52216 / 58.80) between the last
  surface and the specimen. They are not part of the lens table, so the last thickness is the focus
  in air.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 10, at a magnification of 60,
  and the light is traced backwards here.
