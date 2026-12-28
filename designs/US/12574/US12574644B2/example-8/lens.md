# Zoom lens, 16 elements, 20.71 to 67.56 mm, f/4.12

- lens: US12574644B2/example-8
- source: US12574644B2
- example: Example 8, TABLE-US-00036 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.71 to 67.56
- f_number: 4.12
- half_field_deg: 43.91 to 17.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Group Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 8 aspheric surfaces. The focal length is 20.71 to 67.56 mm at f/4.12, with a half field
of 43.91 to 17.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d14 | d22 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.71 | 4.12 | 43.905 | 0.8 | 18.34 | 5.97 | 3.44 | 4.96 | 14.51 |
| 2 | 36.05 | 4.12 | 30.96 | 13.41 | 8.53 | 2.77 | 2.77 | 8.83 | 23.95 |
| 3 | 67.56 | 4.12 | 17.745 | 32.6 | 2 | 1 | 2.3 | 11.07 | 39.01 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.762 | 1.7 | 1.94595 / 18 | element 1 |
| 2 | 55.331 | 7.5 | 1.59282 / 68.6 | element 2 |
| 3 | 760.618 | d3 | air |  |
| 4 | 183.794 | 1.3 | 1.7725 / 49.6 | element 3 |
| 5 | 14.722 | 8.42 | air |  |
| 6 | -47.619 | 1.3 | 1.85155 / 40.1 | element 4, asphere |
| 7 | -704.225 | 0.2 | air | asphere |
| 8 | 86.286 | 3.96 | 1.85478 / 24.8 | element 5 |
| 9 | -45.02 | 1.49 | air |  |
| 10 | -23.082 | 1 | 1.59282 / 68.6 | element 6 |
| 11 | -65.076 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 28.485 | 3.87 | 1.6935 / 53.2 | element 7, asphere |
| 14 | 105.907 | d14 | air | asphere |
| 15 | 23.941 | 1.39 | 1.95375 / 32.3 | element 8 |
| 16 | 14.925 | 5.5 | 1.497 / 81.6 | element 9 |
| 17 | -1850.404 | 4.88 | air |  |
| 18 | -106.096 | 2.64 | 1.60342 / 38 | element 10 |
| 19 | -27.492 | 1 | 1.85451 / 25.2 | element 11 |
| 20 | -82.109 | 0.3 | air |  |
| 21 | 42.022 | 5.9 | 1.497 / 81.5 | element 12, asphere |
| 22 | -20.182 | d22 | air | asphere |
| 23 | -46.07 | 1.8 | 1.94595 / 18 | element 13 |
| 24 | -31.379 | 1.16 | air |  |
| 25 | -44.196 | 1 | 1.77002 / 49.4 | element 14, asphere |
| 26 | 43.227 | d26 | air | asphere |
| 27 | 431.39 | 2.45 | 1.59349 / 67 | element 15 |
| 28 | -76.074 | 5.76 | air |  |
| 29 | -30.895 | 1 | 1.72047 / 34.7 | element 16 |
| 30 | -64.954 | d30 | air |  |
| 31 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.45711E-05 | -2.90267E-07 | 1.2101E-09 | -2.89546E-12 |
| 7 | 0 | 1.82987E-05 | -3.14005E-07 | 1.2014E-09 | -3.43951E-12 |
| 13 | 0 | 9.979E-07 | 2.32833E-08 | 4.07896E-10 | 0 |
| 14 | 0 | 1.00265E-05 | 3.82113E-08 | 4.3399E-10 | 7.09846E-13 |
| 21 | 0 | -1.99923E-05 | 1.43766E-08 | -8.84773E-11 | 0 |
| 22 | 0 | 2.9736E-05 | -5.24644E-08 | -2.28818E-11 | 0 |
| 25 | 0 | 5.12601E-06 | -6.942E-08 | 8.91091E-11 | 0 |
| 26 | 0 | 2.56539E-06 | -1.42392E-08 | 7.41628E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.71 | mm | 0.0828 | printed | TABLE-US-00036 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.905 deg, position 1 | 19.93 | mm | 0.399 | printed | TABLE-US-00036 or the text next to it |
| f_2 | focal length | position 2 | 36.05 | mm | 0.144 | printed | TABLE-US-00036 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.96 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00036 or the text next to it |
| f_3 | focal length | position 3 | 67.56 | mm | 0.27 | printed | TABLE-US-00036 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.745 deg, position 3 | 21.62 | mm | 0.432 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, distance
  to the image.
- **Doubtful values** `ih_1` (calculated 17.4849), `ih_3` (calculated 22.6908): the printed height
  is that without distortion.
