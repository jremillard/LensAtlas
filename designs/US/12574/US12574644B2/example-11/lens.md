# Zoom lens, 14 elements, 20.61 to 67.89 mm, f/4.12 to 4.14

- lens: US12574644B2/example-11
- source: US12574644B2
- example: Example 11, TABLE-US-00051 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.61 to 67.89
- f_number: 4.12 to 4.14
- half_field_deg: 43.84 to 17.66
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 8 aspheric surfaces. The focal length is 20.61 to 67.89 mm at f/4.12 to 4.14, with a
half field of 43.84 to 17.66 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d19 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.61 | 4.12 | 43.84 | 0.8 | 20.05 | 3.69 | 2.29 | 12.01 | 15.51 |
| 2 | 35.77 | 4.13 | 31.14 | 11.55 | 10.07 | 1.8 | 2 | 14.19 | 27.03 |
| 3 | 67.89 | 4.14 | 17.665 | 33.18 | 2 | 1.2 | 4.57 | 12.23 | 41.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.992 | 1.7 | 1.86966 / 20 | element 1 |
| 2 | 59.539 | 6.93 | 1.72916 / 54.7 | element 2 |
| 3 | 606.557 | d3 | air |  |
| 4 | 102.401 | 1.3 | 1.7725 / 49.6 | element 3 |
| 5 | 14.527 | 7.7 | air |  |
| 6 | -45.354 | 1 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 63.357 | 0.2 | air | asphere |
| 8 | 39.522 | 4.17 | 1.7651 / 25.9 | element 5 |
| 9 | -46.114 | 1.87 | air |  |
| 10 | -21.316 | 1 | 1.497 / 81.6 | element 6 |
| 11 | -62.555 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 21.371 | 6.7 | 1.58151 / 64.6 | element 7, asphere |
| 14 | -97.562 | 2.8 | air | asphere |
| 15 | 41.556 | 6.8 | 1.497 / 81.6 | element 8 |
| 16 | -15.675 | 1 | 1.95375 / 32.3 | element 9 |
| 17 | -221.343 | 1.81 | air |  |
| 18 | -27.907 | 1.46 | 1.497 / 81.6 | element 10 |
| 19 | -43.623 | d19 | air |  |
| 20 | 26.707 | 6.18 | 1.4971 / 81.6 | element 11, asphere |
| 21 | -19.704 | d21 | air | asphere |
| 22 | 242.535 | 2.38 | 1.84666 / 23.8 | element 12 |
| 23 | -55.745 | 0.2 | air |  |
| 24 | -44.317 | 1 | 1.76802 / 49.2 | element 13, asphere |
| 25 | 36.495 | d25 | air | asphere |
| 26 | -21.191 | 1 | 1.497 / 81.6 | element 14 |
| 27 | -33 | d27 | air |  |
| 28 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.33601E-06 | -9.43638E-08 | 3.19056E-10 | 3.5181E-13 |
| 7 | 0 | -2.37393E-06 | -1.12512E-07 | 3.66476E-10 | 0 |
| 13 | 0 | -1.54686E-07 | 2.4631E-08 | 4.39748E-11 | 0 |
| 14 | 0 | -2.16974E-06 | 1.82551E-08 | 2.59121E-11 | -6.99778E-13 |
| 20 | 0 | -2.89996E-05 | -1.98848E-09 | -8.38739E-11 | 0 |
| 21 | 0 | 3.89148E-05 | -3.56449E-08 | 1.48904E-10 | 0 |
| 24 | 0 | 3.04171E-05 | -1.22718E-07 | 4.44147E-10 | -6.10321E-13 |
| 25 | 0 | 3.04735E-05 | -4.96099E-08 | 1.76974E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.61 | mm | 0.0824 | printed | TABLE-US-00051 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.84 deg, position 1 | 19.79 | mm | 0.396 | printed | TABLE-US-00051 or the text next to it |
| f_2 | focal length | position 2 | 35.77 | mm | 0.143 | printed | TABLE-US-00051 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.14 deg, position 2 | 21.61 | mm | 0.432 | printed | TABLE-US-00051 or the text next to it |
| f_3 | focal length | position 3 | 67.89 | mm | 0.272 | printed | TABLE-US-00051 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.665 deg, position 3 | 21.62 | mm | 0.432 | printed | TABLE-US-00051 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.2676), `ih_3` (calculated 22.8866): the printed height
  is that without distortion.
