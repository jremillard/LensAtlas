# Microscope zoom lens, 17 elements, 16.4 to 222.7 mm

- lens: US9383566B2/table-13
- source: US9383566B2
- example: Table 13
- type: microscope zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.4 to 222.7
- wavelength_um: 0.5876
- reading: program

## Description

A microscope zoom lens by OLYMPUS CORPORATION from the patent "Zoom image-forming optical system and
microscope equipped therewith". It has 17 elements with spherical surfaces only. The focal length is
16.4 to 222.7 mm, negative. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent, from the side of the objective.

## System

- Object at infinity.
- Stop: surface 18.
- Aperture: an entrance pupil diameter of 5 at the strongest magnification.
- Field: image heights up to 3.
- Image plane: the last thickness is calculated, the paraxial focus at position 1.

| position | focal length | d14 | d17 | d18 | d21 |
|---|---|---|---|---|---|
| 1 | 222.7 | 2.424 | 1 | 1 | 85.232 |
| 2 | 49.5 | 30.866 | 20 | 26.82 | 11.969 |
| 3 | 16.4 | 83.838 | 1 | 1.157 | 3.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 38.772 | air |  |
| 2 | 27.3862 | 4.444 | 1.43875 / 94.93 | element 1 |
| 3 | -11.4894 | 0.889 | 1.51633 / 64.14 | element 2 |
| 4 | -31.6061 | 0.444 | air |  |
| 5 | 119800 | 4.444 | 1.48749 / 70.23 | element 3 |
| 6 | -31.1465 | 0.889 | 1.6134 / 44.27 | element 4 |
| 7 | -151.4758 | 33.882 | air |  |
| 8 | infinity | 13.547 | air |  |
| 9 | 110.2 | 1.8 | 1.58913 / 61.14 | element 5 |
| 10 | 17.116 | 5 | 1.51742 / 52.43 | element 6 |
| 11 | -37.812 | 0.5 | air |  |
| 12 | 110.2 | 3.5 | 1.80518 / 25.42 | element 7 |
| 13 | -45.003 | 2 | 1.738 / 32.26 | element 8 |
| 14 | 50.948 | d14 | air |  |
| 15 | 45.504 | 1.8 | 1.74 / 28.3 | element 9 |
| 16 | 18.7324 | 4.0236 | 1.56883 / 56.36 | element 10 |
| 17 | -36.6004 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 36.6004 | 4.024 | 1.56883 / 56.36 | element 11 |
| 20 | -18.7324 | 1.8 | 1.74 / 28.3 | element 12 |
| 21 | -45.504 | d21 | air |  |
| 22 | -5.8312 | 1.1 | 1.741 / 52.64 | element 13 |
| 23 | -20.0094 | 2.601 | air |  |
| 24 | 11.3525 | 4 | 1.834 / 37.16 | element 14 |
| 25 | -8.1566 | 1.1 | 1.741 / 52.64 | element 15 |
| 26 | 10.4721 | 1.3 | air |  |
| 27 | 54.1094 | 1.1 | 1.72047 / 34.71 | element 16 |
| 28 | 7.1748 | 4 | 1.48749 / 70.23 | element 17 |
| 29 | -7.7492 | 33.181 | air |  |
| 30 | infinity | 0.02999 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -222.7 | mm | 0.891 | printed | table of the focal lengths and lens surface intervals |
| f_2 | focal length | position 2 | -49.5 | mm | 0.198 | printed | table of the focal lengths and lens surface intervals |
| f_3 | focal length | position 3 | -16.4 | mm | 0.0656 | printed | table of the focal lengths and lens surface intervals |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The system has a tube lens and a zoom lens behind it. The focal length is that of both together.
  It is negative because there is an image between them.
- The aperture stop of the patent is close to surface 18, which is flat and has no power.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: the patent prints a stop diameter of 3.2 for it.
