# Microscope objective, 15 elements, 3.33 mm, NA 0.7

- lens: US5940220A/embodiment-2
- source: US5940220A
- example: Embodiment 2
- type: microscope objective
- elements: 15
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
It has 15 elements with spherical surfaces only. The focal length is 3.33 mm, the numerical aperture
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
| 1 | not given | 0.5 | 1.07 | 9.58 |
| 2 | 3.33 | 1 | 3.2 | 7.45 |
| 3 | not given | 1.5 | 6.02 | 4.63 |

The spaces d change between the positions. Their numbers are those of the patent. The cover glass is
printed there too, but not part of the lens table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.781 | 1.1 | 1.5186 / 69.98 | element 1, patent surface 22 |
| 2 | 4.202 | 2.45 | 1.62004 / 36.27 | element 2, patent surface 21 |
| 3 | -15.134 | 1 | 1.5186 / 69.38 | element 3, patent surface 20 |
| 4 | 9.343 | 3.25 | air | patent surface 19 |
| 5 | -4.971 | 2.35 | 1.60342 / 38.03 | element 4, patent surface 18 |
| 6 | 13.774 | 7 | 1.43385 / 95.25 | element 5, patent surface 17 |
| 7 | -9.733 | d15 | air | patent surface 16 |
| 8 | 50.069 | 3.5 | 1.49782 / 82.52 | element 6, patent surface 15 |
| 9 | -9.292 | 1.2 | 1.6968 / 55.6 | element 7, patent surface 14 |
| 10 | 16.261 | 3.2 | 1.56384 / 60.69 | element 8, patent surface 13 |
| 11 | -31.22 | d11 | air | patent surface 12 |
| 12 | 30.244 | 3.8 | 1.43385 / 95.25 | element 9, patent surface 11 |
| 13 | -16.53 | 1.1 | 1.57501 / 41.42 | element 10, patent surface 10 |
| 14 | 27.666 | 3.4 | 1.49782 / 82.52 | element 11, patent surface 9 |
| 15 | -28.808 | 0.2 | air | patent surface 8 |
| 16 | 25.366 | 1.3 | 1.54814 / 45.87 | element 12, patent surface 7 |
| 17 | 11.594 | 4.8 | 1.49782 / 82.52 | element 13, patent surface 6 |
| 18 | -57.931 | 0.2 | air | patent surface 5 |
| 19 | 10.199 | 2.95 | 1.49782 / 82.52 | element 14, patent surface 4 |
| 20 | 23.165 | 0.2 | air | patent surface 3 |
| 21 | 7.414 | 6.07 | 1.713 / 53.93 | element 15, patent surface 2 |
| 22 | 8.624 | 3.11614 | air | patent surface 1, to the paraxial focus |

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
