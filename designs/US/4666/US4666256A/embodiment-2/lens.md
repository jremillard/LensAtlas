# Microscope objective, 12 elements, 1 mm, NA 0.7

- lens: US4666256A/embodiment-2
- source: US4666256A
- example: Embodiment 2
- type: microscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Nippon Kogaku K. K. from the patent "Microscope objective lens". It has 12
elements with spherical surfaces only. The focal length is 1 mm, the numerical aperture on the side
of the specimen 0.7. A correction collar moves lenses inside the objective to suit the thickness of
the cover glass. The table gives 3 settings.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.
- The patent prints this lens scaled to a focal length of 1. The unit is called mm here.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture.
- Field: image heights up to 0.0417.
- Image plane: the last thickness is calculated, the paraxial focus at position 2. It is the focus
  in air, without a cover glass, which the table does not have.

| position | focal length | cover glass | d7 | d11 |
|---|---|---|---|---|
| 1 | not given | 0 | 0.3978 | 1.2143 |
| 2 | 1 | 0.232 | 0.9487 | 0.66342 |
| 3 | not given | 0.348 | 1.3036 | 0.3085 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass is
printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6587 | 0.8583 | 1.6165 / 30.98 | element 1, patent surface 18 |
| 2 | -1.1462 | 0.2552 | 1.61266 / 44.4 | element 2, patent surface 17 |
| 3 | 0.8604 | 1.5774 | air | patent surface 16 |
| 4 | -1.8223 | 0.6263 | 1.49782 / 82.28 | element 3, patent surface 15 |
| 5 | -1.32 | 0.1508 | 1.74 / 28.27 | element 4, patent surface 14 |
| 6 | -6.2412 | 0.5915 | 1.49782 / 82.28 | element 5, patent surface 13 |
| 7 | -1.4498 | d11 | air | patent surface 12 |
| 8 | 9.2691 | 0.232 | 1.6968 / 55.61 | element 6, patent surface 11 |
| 9 | 1.9434 | 1.2062 | 1.43388 / 95.57 | element 7, patent surface 10 |
| 10 | -1.8096 | 0.1738 | 1.6968 / 55.61 | element 8, patent surface 9 |
| 11 | -4.2865 | d7 | air | patent surface 8 |
| 12 | 4.7993 | 1.183 | 1.43388 / 95.57 | element 9, patent surface 7 |
| 13 | -2.2501 | 0.3364 | 1.7552 / 27.54 | element 10, patent surface 6 |
| 14 | -3.2217 | 0.232 | air | patent surface 5 |
| 15 | 2.8114 | 0.4639 | 1.49782 / 82.28 | element 11, patent surface 4 |
| 16 | -45.7324 | 0.0463 | air | patent surface 3 |
| 17 | 1.2772 | 0.6379 | 1.6516 / 58.54 | element 12, patent surface 2 |
| 18 | 1.914 | 1.10895 | air | patent surface 1, to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 1 | mm | 0.004 | printed | text before the table: f = 1.000 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are settings of the correction collar for different cover glasses. The printed focal
  length has no setting next to it. It is compared at position 2, the setting for the usual glass.
- The patent uses the objective at magnification 50 with the image 45.4613 focal lengths behind it,
  and the cover glass has the index 1.49108. So its specimen is not in the focal plane.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to an image height of 9, at a magnification of 50.
  The table is scaled to a focal length of 1. The patent does not print the real focal length. It
  follows as 4.312 from the 245 mm between specimen and image that the text gives for the plots. The
  height here is 9 divided by both.
