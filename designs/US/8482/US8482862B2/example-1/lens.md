# Microscope zoom lens, 16 elements, 50.4 to 1260 mm

- lens: US8482862B2/example-1
- source: US8482862B2
- example: Example 1
- type: microscope zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 50.4 to 1260
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Nikon Corporation from the patent "Variable power optical system for
stereomicroscope". It has 16 elements with spherical surfaces only. With the imaging lens of the
patent the focal length is 50.4 to 1260 mm. The table gives 3 positions.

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
| 1 | 50.4 | 16.61 | 2.4981 | 57.5693 | 66.314 | 2.999 |
| 2 | 320 | 23.73 | 45.3527 | 14.7147 | 39.6074 | 29.7057 |
| 3 | 1260 | 50.06 | 57.1127 | 2.9547 | 2.9856 | 66.3274 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 287.56 | 1.4 | 1.83481 / 42.72 | element 1 |
| 2 | 51.303 | 3.5 | 1.49782 / 82.56 | element 2 |
| 3 | -170.2215 | 0.15 | air |  |
| 4 | 49.6124 | 3.1 | 1.5924 / 68.33 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -89.0973 | 1 | 1.90265 / 35.71 | element 4 |
| 7 | 24.8006 | 1.9 | air |  |
| 8 | -37.0305 | 1.8 | 1.49782 / 82.56 | element 5 |
| 9 | 22.2208 | 3.3 | 1.738 / 32.27 | element 6 |
| 10 | -22.2208 | 1 | 1.729157 / 54.68 | element 7 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 84.9551 | 3.6 | 1.49782 / 82.56 | element 8 |
| 14 | -84.9551 | 0.15 | air |  |
| 15 | 56.4259 | 1.3 | 1.720467 / 34.71 | element 9 |
| 16 | 26.564 | 3.1 | 1.49782 / 82.56 | element 10 |
| 17 | -143.7045 | d17 | air |  |
| 18 | -105.2698 | 1.4 | 1.49782 / 82.56 | element 11 |
| 19 | 105.2698 | 0.3 | air |  |
| 20 | 18.7056 | 3.7 | 1.5927 / 35.3 | element 12 |
| 21 | -204.547 | 1.4 | 1.83481 / 42.72 | element 13 |
| 22 | 19.6043 | 7 | 1.48749 / 70.45 | element 14 |
| 23 | 19.5959 | 7 | air |  |
| 24 | 212 | 3 | 1.49782 / 82.56 | element 15 |
| 25 | -65.1 | 2 | 1.57501 / 41.49 | element 16 |
| 26 | -150 | 2 | air |  |
| 27 | infinity | 22 | 1.56883 / 56.32 |  |
| 28 | infinity | 183.62535 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.4 | mm | 0.202 | printed | zoom data, position 1 |
| f_2 | focal length | position 2 | 320 | mm | 1.28 | printed | zoom data, position 2 |
| f_3 | focal length | position 3 | 1260 | mm | 5.04 | printed | zoom data, position 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens is afocal: parallel light leaves it. The printed focal length is that of the zoom
  lens with the imaging lens of the same patent, so both are in the prescription. Surfaces 24 to 28
  are the imaging lens.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Field: the plots of the patent are labelled up to this height.
