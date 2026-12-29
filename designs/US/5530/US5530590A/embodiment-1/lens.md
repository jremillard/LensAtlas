# Microscope objective, 13 elements, 2.892 mm, NA 1.15

- lens: US5530590A/embodiment-1
- source: US5530590A
- example: Embodiment 1
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.892
- numerical_aperture: 1.15
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Co., Ltd. from the patent "Liquid-immersion type objective
lens system for microscopes". It has 13 elements with spherical surfaces only. The focal length is
2.892 mm, the numerical aperture on the side of the specimen 1.15. A correction collar moves lenses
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

| position | focal length | cover glass | working distance | d5 | d9 |
|---|---|---|---|---|---|
| 1 | not given | 0.15 | 0.291 | 0.85 | 0.352 |
| 2 | 2.892 | 0.175 | 0.27 | 0.802 | 0.4 |
| 3 | not given | 0.2 | 0.25 | 0.752 | 0.45 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass
and the working distance are printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.9216 | 3.9133 | 1.59551 / 39.21 | element 1, patent surface 19 |
| 2 | -76.253 | 2.8593 | 1.49831 / 65.03 | element 2, patent surface 18 |
| 3 | 3.6364 | 1.5801 | air | patent surface 17 |
| 4 | -4.1061 | 7.7834 | 1.52944 / 51.72 | element 3, patent surface 16 |
| 5 | 5.3902 | 6.7 | 1.497 / 81.61 | element 4, patent surface 15 |
| 6 | -8.7057 | 0.12 | air | patent surface 14 |
| 7 | 19.6199 | 1.0012 | 1.6134 / 43.84 | element 5, patent surface 13 |
| 8 | 5.4177 | 5.8 | 1.43875 / 94.97 | element 6, patent surface 12 |
| 9 | -6.4029 | 1.1 | 1.7865 / 50 | element 7, patent surface 11 |
| 10 | -15.4103 | d9 | air | patent surface 10 |
| 11 | 7.8211 | 3.7 | 1.43875 / 94.97 | element 8, patent surface 9 |
| 12 | -202.1692 | 1.15 | 1.7865 / 50 | element 9, patent surface 8 |
| 13 | 6.3 | 4.8 | 1.43875 / 94.97 | element 10, patent surface 7 |
| 14 | -10.1548 | d5 | air | patent surface 6 |
| 15 | 9.5242 | 2.4 | 1.7865 / 50 | element 11, patent surface 5 |
| 16 | -54.9121 | 0.2 | air | patent surface 4 |
| 17 | 2.66 | 2.7155 | 1.7865 / 50 | element 12, patent surface 3 |
| 18 | 0.8003 | 0.69 | 1.50378 / 66.81 | element 13, patent surface 2 |
| 19 | infinity | 0.26937 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 2.892 | mm | 0.0116 | printed | text before the table: f = 2.892 |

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
