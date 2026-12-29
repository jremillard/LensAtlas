# Microscope zoom lens, 15 elements, 56 to 1008 mm

- lens: US8482862B2/example-2
- source: US8482862B2
- example: Example 2
- type: microscope zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 56 to 1008
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Nikon Corporation from the patent "Variable power optical system for
stereomicroscope". It has 15 elements with spherical surfaces only. With the imaging lens of the
patent the focal length is 56 to 1008 mm. The table gives 3 positions.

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
| 1 | 56 | 15.25 | 3.0603 | 51.8376 | 59.1889 | 3.1509 |
| 2 | 320 | 22.29 | 41.162 | 13.7359 | 33.3335 | 29.0064 |
| 3 | 1008 | 42.13 | 51.5094 | 3.3885 | 3.3893 | 58.9505 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1096.3408 | 1.5 | 1.744 / 44.79 | element 1 |
| 2 | 44.998 | 3.7 | 1.56907 / 71.31 | element 2 |
| 3 | -140.512 | 0.2 | air |  |
| 4 | 46.813 | 3 | 1.49782 / 82.56 | element 3 |
| 5 | -5381.3812 | d5 | air |  |
| 6 | -53.7185 | 1.5 | 1.804 / 46.58 | element 4 |
| 7 | 21.8338 | 1.1 | air |  |
| 8 | -61.5539 | 1.5 | 1.804 / 46.58 | element 5 |
| 9 | infinity | 0.2 | air |  |
| 10 | 26.409 | 3.2 | 1.738 / 32.27 | element 6 |
| 11 | -26.409 | 1 | 1.5924 / 68.33 | element 7 |
| 12 | 39.7526 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 117.695 | 2 | 1.56907 / 71.31 | element 8 |
| 15 | -176.2328 | 0.2 | air |  |
| 16 | 55.968 | 1.5 | 1.738 / 32.27 | element 9 |
| 17 | 24.995 | 3.6 | 1.56907 / 71.31 | element 10 |
| 18 | -96.3689 | d18 | air |  |
| 19 | -79.4787 | 1.5 | 1.603001 / 65.44 | element 11 |
| 20 | 161.8346 | 0.2 | air |  |
| 21 | 19.3029 | 2.8 | 1.5927 / 35.3 | element 12 |
| 22 | 71.514 | 4.7 | 1.804 / 46.58 | element 13 |
| 23 | 18.5019 | 7 | air |  |
| 24 | 212 | 3 | 1.49782 / 82.56 | element 14 |
| 25 | -65.1 | 2 | 1.57501 / 41.49 | element 15 |
| 26 | -150 | 2 | air |  |
| 27 | infinity | 22 | 1.56883 / 56.32 |  |
| 28 | infinity | 183.6218 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 56 | mm | 0.224 | printed | zoom data, position 1 |
| f_2 | focal length | position 2 | 320 | mm | 1.28 | printed | zoom data, position 2 |
| f_3 | focal length | position 3 | 1008 | mm | 4.03 | printed | zoom data, position 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens is afocal: parallel light leaves it. The printed focal length is that of the zoom
  lens with the imaging lens of the same patent, so both are in the prescription. Surfaces 24 to 28
  are the imaging lens.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
