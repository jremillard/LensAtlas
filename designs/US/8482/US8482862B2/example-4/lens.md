# Microscope zoom lens, 15 elements, 60 to 1320 mm

- lens: US8482862B2/example-4
- source: US8482862B2
- example: Example 4
- type: microscope zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 60 to 1320
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Nikon Corporation from the patent "Variable power optical system for
stereomicroscope". It has 15 elements with spherical surfaces only. With the imaging lens of the
patent the focal length is 60 to 1320 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent, from the side of the objective.

## System

- Object at infinity.
- Stop: surface 12.
- Aperture: see the table.
- Field: image heights up to 11.
- Image plane: the last thickness is calculated, the paraxial focus at position 1.

| position | focal length | F-number | d5 | d11 | d12 | d17 |
|---|---|---|---|---|---|---|
| 1 | 60 | 17.98 | 2.0203 | 54.9548 | 61.5439 | 1.9831 |
| 2 | 320 | 24.63 | 41.1667 | 15.8085 | 38.5006 | 25.0264 |
| 3 | 1320 | 52.51 | 54.2305 | 2.7446 | 2.7589 | 60.7681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.5794 | 1 | 1.83481 / 42.72 | element 1 |
| 2 | 39.4084 | 3.2238 | 1.49782 / 82.56 | element 2 |
| 3 | 287.8836 | 0.15 | air |  |
| 4 | 50.0571 | 3.2788 | 1.49782 / 82.56 | element 3 |
| 5 | -322.0492 | d5 | air |  |
| 6 | -61.7273 | 1 | 1.90265 / 35.71 | element 4 |
| 7 | 25.1793 | 1.6364 | air |  |
| 8 | -48.592 | 1.2135 | 1.48749 / 70.45 | element 5 |
| 9 | 19.111 | 2.9464 | 1.738 / 32.27 | element 6 |
| 10 | -21.6847 | 1 | 1.67 / 57.36 | element 7 |
| 11 | 196.2649 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 76.1594 | 2.2658 | 1.49782 / 82.56 | element 8 |
| 14 | -92.984 | 0.15 | air |  |
| 15 | 50.9968 | 5.7558 | 1.720467 / 34.71 | element 9 |
| 16 | 23.5607 | 2.9688 | 1.49782 / 82.56 | element 10 |
| 17 | -142.8948 | d17 | air |  |
| 18 | -78.5974 | 1.6409 | 1.56883 / 56.32 | element 11 |
| 19 | 103.7739 | 7.274 | air |  |
| 20 | 21.4911 | 6 | 1.5927 / 35.3 | element 12 |
| 21 | 174.2473 | 6 | 1.788 / 47.38 | element 13 |
| 22 | 19.5467 | 7 | air |  |
| 23 | 212 | 3 | 1.49782 / 82.56 | element 14 |
| 24 | -65.1 | 2 | 1.57501 / 41.49 | element 15 |
| 25 | -150 | 2 | air |  |
| 26 | infinity | 22 | 1.56883 / 56.32 |  |
| 27 | infinity | 183.62949 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 60 | mm | 0.24 | printed | zoom data, position 1 |
| f_2 | focal length | position 2 | 320 | mm | 1.28 | printed | zoom data, position 2 |
| f_3 | focal length | position 3 | 1320 | mm | 5.28 | printed | zoom data, position 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens is afocal: parallel light leaves it. The printed focal length is that of the zoom
  lens with the imaging lens of the same patent, so both are in the prescription. Surfaces 23 to 27
  are the imaging lens.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
