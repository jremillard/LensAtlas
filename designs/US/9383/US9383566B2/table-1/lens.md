# Microscope zoom lens, 19 elements, 61.1 to 830.6 mm

- lens: US9383566B2/table-1
- source: US9383566B2
- example: Table 1
- type: microscope zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 61.1 to 830.6
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by OLYMPUS CORPORATION from the patent "Zoom image-forming optical system and
microscope equipped therewith". It has 19 elements with spherical surfaces only. The focal length is
61.1 to 830.6 mm, negative. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent, from the side of the objective.

## System

- Object at infinity.
- Stop: surface 18.
- Aperture: an entrance pupil diameter of 15 at the strongest magnification.
- Field: image heights up to 5.5.
- Image plane: the last thickness is calculated, the paraxial focus at position 1.

| position | focal length | d14 | d17 | d18 | d21 |
|---|---|---|---|---|---|
| 1 | 830.6 | 2.424 | 1 | 1 | 85.232 |
| 2 | 145.8 | 43.53 | 20 | 20.45 | 5.676 |
| 3 | 61.1 | 83.838 | 1 | 1.157 | 3.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 98.141 | air |  |
| 2 | 52.1991 | 9 | 1.497 / 81.54 | element 1 |
| 3 | -34.3313 | 4 | 1.72047 / 34.71 | element 2 |
| 4 | -82.2406 | 0.5 | air |  |
| 5 | 55.7603 | 9 | 1.72342 / 37.95 | element 3 |
| 6 | -251.2977 | 3.5 | 1.6134 / 44.27 | element 4 |
| 7 | 36.2202 | 67.188 | air |  |
| 8 | infinity | 15.664 | air |  |
| 9 | 38.0153 | 2 | 1.72047 / 34.71 | element 5 |
| 10 | 17.7201 | 4 | 1.48749 / 70.23 | element 6 |
| 11 | -47.5765 | 0.5 | air |  |
| 12 | 120 | 3 | 1.8081 / 22.76 | element 7 |
| 13 | -21.9602 | 3.47 | 1.72047 / 34.71 | element 8 |
| 14 | 37.1922 | d14 | air |  |
| 15 | 46.4387 | 1.816 | 1.7552 / 27.51 | element 9 |
| 16 | 20.9425 | 4.011 | 1.56384 / 60.67 | element 10 |
| 17 | -36.2791 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 36.2791 | 4.011 | 1.56384 / 60.67 | element 11 |
| 20 | -20.9425 | 1.816 | 1.7552 / 27.51 | element 12 |
| 21 | -46.4387 | d21 | air |  |
| 22 | -22.9648 | 2.299 | 1.741 / 52.64 | element 13 |
| 23 | 41.0097 | 4.154 | air |  |
| 24 | 17.23 | 2.291 | 1.834 / 37.16 | element 14 |
| 25 | -11.3752 | 1.127 | 1.741 / 52.64 | element 15 |
| 26 | 12.9604 | 2 | air |  |
| 27 | 53.3076 | 1.124 | 1.74 / 28.3 | element 16 |
| 28 | 13.5951 | 2.811 | 1.51633 / 64.14 | element 17 |
| 29 | -32.7286 | 0.562 | air |  |
| 30 | 14.6817 | 3.373 | 1.72342 / 37.95 | element 18 |
| 31 | -15.1827 | 1.124 | 1.6134 / 44.27 | element 19 |
| 32 | 10.7655 | 37.958 | air |  |
| 33 | infinity | -0.03647 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -830.6 | mm | 3.32 | printed | table of the focal lengths and lens surface intervals |
| f_2 | focal length | position 2 | -145.8 | mm | 0.583 | printed | table of the focal lengths and lens surface intervals |
| f_3 | focal length | position 3 | -61.1 | mm | 0.244 | printed | table of the focal lengths and lens surface intervals |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The system has a tube lens and a zoom lens behind it. The focal length is that of both together.
  It is negative because there is an image between them.
- The aperture stop of the patent is close to surface 18, which is flat and has no power.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: the patent prints a stop diameter of 5.54 for it.
