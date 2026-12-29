# Microscope zoom lens, 14 elements, 50.4 to 806.4 mm

- lens: US8482862B2/example-5
- source: US8482862B2
- example: Example 5
- type: microscope zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50.4 to 806.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Nikon Corporation from the patent "Variable power optical system for
stereomicroscope". It has 14 elements with spherical surfaces only. With the imaging lens of the
patent the focal length is 50.4 to 806.4 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent, from the side of the objective.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: see the table.
- Field: image heights up to 11.
- Image plane: the last thickness is calculated, the paraxial focus at position 1.

| position | focal length | F-number | d5 | d12 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 50.4 | 15.83 | 1.6437 | 51.9085 | 61.5685 | 2.5104 |
| 2 | 255.4 | 22.58 | 40.851 | 12.7012 | 35.2907 | 28.7882 |
| 3 | 806.4 | 41.89 | 52.8087 | 0.7435 | 3.2384 | 60.8405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.8702 | 3.0654 | 1.83481 / 42.72 | element 1 |
| 2 | 31.6153 | 3.2177 | 1.49782 / 82.56 | element 2 |
| 3 | -228.38 | 0.15 | air |  |
| 4 | 28.7188 | 1.8757 | 1.49782 / 82.56 | element 3 |
| 5 | 35.1807 | d5 | air |  |
| 6 | -115.122 | 1 | 1.804 / 46.58 | element 4 |
| 7 | 14.6475 | 2.3715 | air |  |
| 8 | -35.7682 | 1 | 1.804 / 46.58 | element 5 |
| 9 | 109.2343 | 0.15 | air |  |
| 10 | 26.3386 | 2.8565 | 1.738 / 32.27 | element 6 |
| 11 | -28.2457 | 1.0715 | 1.5924 / 68.33 | element 7 |
| 12 | -55.9329 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 144.2578 | 5 | 1.56907 / 71.31 | element 8 |
| 15 | -106.328 | 2.7622 | air |  |
| 16 | 82.6294 | 5 | 1.738 / 32.27 | element 9 |
| 17 | 29.5478 | 2.9283 | 1.56907 / 71.31 | element 10 |
| 18 | -88.9623 | d18 | air |  |
| 19 | -77.9499 | 1 | 1.67 / 57.36 | element 11 |
| 20 | 27.0867 | 2.1691 | 1.749505 / 35.33 | element 12 |
| 21 | 95.2686 | 8 | air |  |
| 22 | 212 | 3 | 1.49782 / 82.56 | element 13 |
| 23 | -65.1 | 2 | 1.57501 / 41.49 | element 14 |
| 24 | -150 | 2 | air |  |
| 25 | infinity | 22 | 1.56883 / 56.32 |  |
| 26 | infinity | 183.44521 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | zoom data, position 1 |
| f_2 | focal length | position 2 | 255.4 | mm | 1.02 | printed | zoom data, position 2 |
| f_3 | focal length | position 3 | 806.4 | mm | 3.23 | printed | zoom data, position 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens is afocal: parallel light leaves it. The printed focal length is that of the zoom
  lens with the imaging lens of the same patent, so both are in the prescription. Surfaces 22 to 26
  are the imaging lens.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
