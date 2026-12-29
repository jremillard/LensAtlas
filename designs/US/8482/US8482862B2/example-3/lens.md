# Microscope zoom lens, 14 elements, 63 to 1000 mm

- lens: US8482862B2/example-3
- source: US8482862B2
- example: Example 3
- type: microscope zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 63 to 1000
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Nikon Corporation from the patent "Variable power optical system for
stereomicroscope". It has 14 elements with spherical surfaces only. With the imaging lens of the
patent the focal length is 63 to 1000 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent, from the side of the objective.

## System

- Object at infinity.
- Stop: surface 11.
- Aperture: see the table.
- Field: image heights up to 11.
- Image plane: the last thickness is calculated, the paraxial focus at position 1.

| position | focal length | F-number | d5 | d10 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 63 | 17.74 | 2.5379 | 41.4895 | 45.8266 | 2.9876 |
| 2 | 320 | 25.57 | 32.1031 | 11.9243 | 26.2442 | 22.57 |
| 3 | 1000 | 47.28 | 41.0906 | 2.9368 | 2.5168 | 46.2974 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.3187 | 1 | 1.83481 / 42.72 | element 1 |
| 2 | 35.8739 | 3.81 | 1.49782 / 82.56 | element 2 |
| 3 | -71.1085 | 0.15 | air |  |
| 4 | 28.0389 | 3.504 | 1.5186 / 69.89 | element 3 |
| 5 | 46.4803 | d5 | air |  |
| 6 | -51.7687 | 1 | 1.7725 / 49.61 | element 4 |
| 7 | 22.6357 | 1.5889 | air |  |
| 8 | -36.4262 | 1 | 1.67 / 57.36 | element 5 |
| 9 | 12.7421 | 2.5048 | 1.738 / 32.27 | element 6 |
| 10 | -102.6546 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 54.9136 | 2.4318 | 1.5168 / 64.12 | element 7 |
| 13 | -92.0011 | 0.15 | air |  |
| 14 | 47.4764 | 1 | 1.749505 / 35.33 | element 8 |
| 15 | 20.6148 | 3.4738 | 1.49782 / 82.56 | element 9 |
| 16 | -74.8541 | d16 | air |  |
| 17 | -62.841 | 1 | 1.734 / 51.51 | element 10 |
| 18 | 133.508 | 0.695 | air |  |
| 19 | 21.1808 | 6.8052 | 1.69895 / 30.13 | element 11 |
| 20 | 75.2274 | 1 | 1.83481 / 42.72 | element 12 |
| 21 | 19.8119 | 7 | air |  |
| 22 | 212 | 3 | 1.49782 / 82.56 | element 13 |
| 23 | -65.1 | 2 | 1.57501 / 41.49 | element 14 |
| 24 | -150 | 2 | air |  |
| 25 | infinity | 22 | 1.56883 / 56.32 |  |
| 26 | infinity | 183.61856 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 63 | mm | 0.252 | printed | zoom data, position 1 |
| f_2 | focal length | position 2 | 320 | mm | 1.28 | printed | zoom data, position 2 |
| f_3 | focal length | position 3 | 1000 | mm | 4 | printed | zoom data, position 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens is afocal: parallel light leaves it. The printed focal length is that of the zoom
  lens with the imaging lens of the same patent, so both are in the prescription. Surfaces 22 to 26
  are the imaging lens.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
