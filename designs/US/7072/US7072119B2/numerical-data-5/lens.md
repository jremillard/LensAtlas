# Microscope zoom lens, 16 elements, 54 to 864 mm

- lens: US7072119B2/numerical-data-5
- source: US7072119B2
- example: Numerical data 5
- type: microscope zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 54 to 864
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by Olympus Corporation from the patent "Afocal zoom lens for microscopes". It
has 16 elements with spherical surfaces only. With the imaging lens of the patent the focal length
is 54 to 864 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent, from the side of the objective.

## System

- Object at infinity.
- Stop: surface 14.
- Aperture: see the table.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

| position | focal length | entrance pupil diameter | d5 | d10 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 54 | 3.456 | 0.404 | 23.819 | 40.413 | 0.483 |
| 2 | 360 | 18 | 19.61 | 4.614 | 22.512 | 18.385 |
| 3 | 864 | 22 | 23.433 | 0.791 | 4.303 | 36.593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.9444 | 3.7346 | 1.43875 / 94.93 | element 1 |
| 2 | -46.3547 | 1.8217 | 1.68893 / 31.07 | element 2 |
| 3 | -180.974 | 0.25 | air |  |
| 4 | 33.7155 | 2.8449 | 1.56907 / 71.3 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | 52.1293 | 3.2408 | 1.7847 / 26.29 | element 4 |
| 7 | -29.0932 | 1.3025 | 1.741 / 52.64 | element 5 |
| 8 | 19.2144 | 2.1443 | air |  |
| 9 | -60.3387 | 1.8 | 1.755 / 52.32 | element 6 |
| 10 | 556.9835 | d10 | air |  |
| 11 | -15.2124 | 1.4 | 1.788 / 47.37 | element 7 |
| 12 | 22.7388 | 1.4606 | 1.68893 / 31.07 | element 8 |
| 13 | 130.3733 | 3 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 107.7266 | 2.2666 | 1.56907 / 71.3 | element 9 |
| 16 | -36.2893 | 0.2 | air |  |
| 17 | 40.7491 | 1.6709 | 1.834 / 37.16 | element 10 |
| 18 | 23.1439 | 2.7546 | 1.43875 / 94.93 | element 11 |
| 19 | -97.7421 | d19 | air |  |
| 20 | -55.2552 | 1.6731 | 1.68893 / 31.07 | element 12 |
| 21 | -28.8866 | 1.3157 | 1.741 / 52.64 | element 13 |
| 22 | -579.261 | 30 | air |  |
| 23 | 37.966 | 3 | 1.51742 / 52.43 | element 14 |
| 24 | 134.562 | 2.08 | air |  |
| 25 | 31.192 | 3.5 | 1.48749 / 70.23 | element 15 |
| 26 | 340.249 | 2 | 1.58267 / 46.42 | element 16 |
| 27 | 24.76 | 22 | air |  |
| 28 | infinity | 100 | 1.51633 / 64.14 |  |
| 29 | infinity | 0 | air |  |
| 30 | infinity | 65 | 1.56883 / 56.36 |  |
| 31 | infinity | 53.2061 | air |  |
| 32 | infinity | 0 | air | to the image |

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
  lens with the imaging lens of the same patent, so both are in the prescription. Surfaces 23 to 32
  are the imaging lens.
- The table does not give the distance between the two lenses. 30 mm is assumed. It has almost no
  effect on the focal length, because the light is parallel there.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: the patent prints the numerical aperture on the side of the image: 0.032, 0.025,
  0.01273.
- Field: the plots of the patent are labelled up to this height.
