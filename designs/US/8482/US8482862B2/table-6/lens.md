# Microscope zoom lens, 13 elements, 50.4 to 806.4 mm

- lens: US8482862B2/table-6
- source: US8482862B2
- example: Table 6
- type: microscope zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50.4 to 806.4
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Nikon Corporation from the patent "Variable power optical system for
stereomicroscope". It has 13 elements with spherical surfaces only. With the imaging lens of the
patent the focal length is 50.4 to 806.4 mm. The table gives 3 positions.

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
| 1 | 50.4 | 15.69 | 1.0096 | 56.2825 | 64.1268 | 1.067 |
| 2 | 252.4 | 22.39 | 43.331 | 13.9612 | 35.9252 | 29.2686 |
| 3 | 806.4 | 42.07 | 56.5269 | 0.7653 | 0.757 | 64.4368 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.084 | 1 | 1.83481 / 42.72 | element 1 |
| 2 | 53.2279 | 2.6938 | 1.49782 / 82.56 | element 2 |
| 3 | -335.807 | 0.15 | air |  |
| 4 | 45.585 | 2.45 | 1.49782 / 82.56 | element 3 |
| 5 | 210.0983 | d5 | air |  |
| 6 | 49.1503 | 1 | 1.804 / 46.58 | element 4 |
| 7 | 19.4288 | 5.255 | air |  |
| 8 | -24.7077 | 1.6091 | 1.5924 / 68.33 | element 5 |
| 9 | 23.994 | 5 | 1.738 / 32.27 | element 6 |
| 10 | -146.792 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 167.1732 | 5 | 1.56907 / 71.31 | element 7 |
| 13 | -126.224 | 6.3761 | air |  |
| 14 | 71.7975 | 5 | 1.738 / 32.27 | element 8 |
| 15 | 30.3223 | 2.8264 | 1.56907 / 71.31 | element 9 |
| 16 | -110.342 | d16 | air |  |
| 17 | -74.8231 | 2.059 | 1.749505 / 35.33 | element 10 |
| 18 | -28.1913 | 1 | 1.67 / 57.36 | element 11 |
| 19 | 127.0133 | 8 | air |  |
| 20 | 212 | 3 | 1.49782 / 82.56 | element 12 |
| 21 | -65.1 | 2 | 1.57501 / 41.49 | element 13 |
| 22 | -150 | 2 | air |  |
| 23 | infinity | 22 | 1.56883 / 56.32 |  |
| 24 | infinity | 183.40294 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | zoom data, position 1 |
| f_2 | focal length | position 2 | 252.4 | mm | 1.01 | printed | zoom data, position 2 |
| f_3 | focal length | position 3 | 806.4 | mm | 3.23 | printed | zoom data, position 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens is afocal: parallel light leaves it. The printed focal length is that of the zoom
  lens with the imaging lens of the same patent, so both are in the prescription. Surfaces 20 to 24
  are the imaging lens.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
