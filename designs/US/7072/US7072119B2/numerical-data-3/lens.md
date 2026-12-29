# Microscope zoom lens, 15 elements, 45 to 1250 mm

- lens: US7072119B2/numerical-data-3
- source: US7072119B2
- example: Numerical data 3
- type: microscope zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45 to 1250
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Olympus Corporation from the patent "Afocal zoom lens for microscopes". It
has 15 elements with spherical surfaces only. With the imaging lens of the patent the focal length
is 45 to 1250 mm. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | entrance pupil diameter | d5 | d10 | d12 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 45 | 2.88 | 0.392 | 26.206 | 15.901 | 25.007 | 1.187 |
| 2 | 360 | 18 | 33.819 | 2.041 | 6.638 | 23.71 | 2.484 |
| 3 | 1250 | 24 | 36.692 | 4.789 | 1.018 | 0.925 | 25.269 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.2951 | 3.7959 | 1.497 / 81.54 | element 1 |
| 2 | -55.7625 | 2.6 | 1.72825 / 28.46 | element 2 |
| 3 | -185.593 | 0.25 | air |  |
| 4 | 55.2449 | 2.5513 | 1.56907 / 71.3 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | 34.9024 | 3.2865 | 1.7847 / 26.29 | element 4 |
| 7 | -26.0188 | 1.4898 | 1.741 / 52.64 | element 5 |
| 8 | 21.4048 | 1.7059 | air |  |
| 9 | -37.9087 | 1.7856 | 1.741 / 52.64 | element 6 |
| 10 | 24.7416 | d10 | air |  |
| 11 | -24.9718 | 1.8 | 1.741 / 52.64 | element 7 |
| 12 | 631.4463 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 78.5147 | 2.6378 | 1.56907 / 71.3 | element 8 |
| 15 | -44.4687 | 0.2 | air |  |
| 16 | 32.7895 | 1.65 | 1.834 / 37.16 | element 9 |
| 17 | 18.486 | 4.0922 | 1.497 / 81.54 | element 10 |
| 18 | -42.954 | d18 | air |  |
| 19 | -44.0524 | 1.8628 | 1.7552 / 27.51 | element 11 |
| 20 | -24.3713 | 1.6 | 1.741 / 52.64 | element 12 |
| 21 | 89.3433 | 30 | air |  |
| 22 | 37.966 | 3 | 1.51742 / 52.43 | element 13 |
| 23 | 134.562 | 2.08 | air |  |
| 24 | 31.192 | 3.5 | 1.48749 / 70.23 | element 14 |
| 25 | 340.249 | 2 | 1.58267 / 46.42 | element 15 |
| 26 | 24.76 | 22 | air |  |
| 27 | infinity | 100 | 1.51633 / 64.14 |  |
| 28 | infinity | 0 | air |  |
| 29 | infinity | 65 | 1.56883 / 56.36 |  |
| 30 | infinity | 53.2061 | air |  |
| 31 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45 | mm | 0.18 | printed | zoom data, position 1 |
| f_2 | focal length | position 2 | 360 | mm | 1.44 | printed | zoom data, position 2 |
| f_3 | focal length | position 3 | 1250 | mm | 5 | printed | zoom data, position 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens is afocal: parallel light leaves it. The printed focal length is that of the zoom
  lens with the imaging lens of the same patent, so both are in the prescription. Surfaces 22 to 31
  are the imaging lens.
- The table does not give the distance between the two lenses. 30 mm is assumed. It has almost no
  effect on the focal length, because the light is parallel there.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: the patent prints the numerical aperture on the side of the image: 0.032, 0.025, 0.0096.
  The last one is printed as 0.00096, taken as a misprint because only 0.0096 gives a pupil like
  those of the other zoom lenses.
- Field: the plots of the patent are labelled up to this height.
