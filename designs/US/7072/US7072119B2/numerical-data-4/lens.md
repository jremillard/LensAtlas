# Microscope zoom lens, 15 elements, 54 to 864 mm

- lens: US7072119B2/numerical-data-4
- source: US7072119B2
- example: Numerical data 4
- type: microscope zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 54 to 864
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Olympus Corporation from the patent "Afocal zoom lens for microscopes". It
has 15 elements with spherical surfaces only. With the imaging lens of the patent the focal length
is 54 to 864 mm. The table gives 3 positions.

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

| position | focal length | entrance pupil diameter | d5 | d10 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 54 | 3.24 | 0.368 | 29.982 | 29.478 | 9.218 |
| 2 | 360 | 18 | 27.168 | 3.182 | 27.569 | 11.126 |
| 3 | 864 | 22 | 29.776 | 0.574 | -0.255 | 38.951 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.4154 | 4.0083 | 1.43875 / 94.93 | element 1 |
| 2 | -46.1254 | 2 | 1.68893 / 31.07 | element 2 |
| 3 | -139.727 | 0.25 | air |  |
| 4 | 52.2809 | 2.1703 | 1.603 / 65.44 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | 63.3929 | 3.5049 | 1.7847 / 26.29 | element 4 |
| 7 | -19.3362 | 1.5103 | 1.741 / 52.64 | element 5 |
| 8 | 16.1879 | 1.3419 | air |  |
| 9 | -18.7999 | 1.8 | 1.755 / 52.32 | element 6 |
| 10 | 95.7422 | d10 | air |  |
| 11 | -213.202 | 1.8 | 1.834 / 37.16 | element 7 |
| 12 | infinity | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 277.7207 | 1.8148 | 1.56907 / 71.3 | element 8 |
| 15 | -60.8805 | 0.2 | air |  |
| 16 | 71.4519 | 0.968 | 1.834 / 37.16 | element 9 |
| 17 | 38.4312 | 2.686 | 1.43875 / 94.93 | element 10 |
| 18 | -65.9166 | d18 | air |  |
| 19 | -123.656 | 1.5 | 1.76182 / 26.52 | element 11 |
| 20 | -73.6322 | 1.4 | 1.741 / 52.64 | element 12 |
| 21 | 2395.896 | 30 | air |  |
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
| f_1 | focal length | position 1 | 54 | mm | 0.216 | printed | zoom data, position 1 |
| f_2 | focal length | position 2 | 360 | mm | 1.44 | printed | zoom data, position 2 |
| f_3 | focal length | position 3 | 864 | mm | 3.46 | printed | zoom data, position 3 |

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
- Aperture: the patent prints the numerical aperture on the side of the image: 0.03, 0.025, 0.01273.
- Field: the plots of the patent are labelled up to this height.
