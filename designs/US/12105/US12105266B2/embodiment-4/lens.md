# Miniature camera lens, 6 elements, 3.525 mm, f/1.8

- lens: US12105266B2/embodiment-4
- source: US12105266B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.525
- f_number: 1.8
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.525 mm at f/1.8, with a half field of
41.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.244 | air | stop in the patent, stop |
| 2 | 1.32 | 0.546 | 1.5267 / 76.6 | 1 in the patent, element 1, asphere |
| 3 | 3.608 | 0.124 | air | 2 in the patent, asphere |
| 4 | 6.838 | 0.2 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 4.488 | 0.237 | air | 4 in the patent, asphere |
| 6 | 11.136 | 0.231 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 9.665 | 0.182 | air | 6 in the patent, asphere |
| 8 | 4.103 | 0.24 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 2.959 | 0.305 | air | 8 in the patent, asphere |
| 10 | 5.266 | 0.631 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.54 | 0.265 | air | 10 in the patent, asphere |
| 12 | -4.195 | 0.347 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.378 | 0.283 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.489 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.53433 | 1.5561E-02 | 1.7202E-01 | -9.6502E-01 | 3.559E+00 | -8.2173E+00 | 1.1975E+01 | -1.0746E+01 |
| 3 | 12.394 | -8.3018E-02 | 1.2479E-03 | -3.2291E-01 | 1.7194E+00 | -6.1794E+00 | 1.3402E+01 | -1.7288E+01 |
| 4 | 46.78 | -1.053E-01 | 9.9618E-02 | -1.9979E-01 | 1.1065E+00 | -3.5995E+00 | 7.7838E+00 | -1.0497E+01 |
| 5 | -8.3991 | -5.7129E-02 | 6.6111E-01 | -5.6974E+00 | 3.4549E+01 | -1.2593E+02 | 2.8279E+02 | -3.8082E+02 |
| 6 | -118.62 | -1.6066E-01 | 4.7975E-01 | -3.459E+00 | 1.3658E+01 | -3.6629E+01 | 6.3416E+01 | -6.6763E+01 |
| 7 | -251.16 | -2.1571E-01 | 4.699E-01 | -1.2931E+00 | 1.1733E+00 | 1.8288E+00 | -7.796E+00 | 1.1475E+01 |
| 8 | -296.26 | -9.6238E-02 | -1.4242E+00 | 7.446E+00 | -2.2422E+01 | 4.3315E+01 | -5.4126E+01 | 4.2123E+01 |
| 9 | -79.93 | -1.5056E-01 | -4.2381E-01 | 1.5652E+00 | -2.9099E+00 | 3.3346E+00 | -2.3058E+00 | 9.2672E-01 |
| 10 | -5.3043 | -9.894E-03 | -6.379E-02 | 6.4131E-02 | -3.202E-02 | -8.0988E-03 | 1.4728E-02 | -5.7795E-03 |
| 11 | -4.2602 | 1.0534E-01 | -1.9724E-01 | 3.2036E-01 | -2.7669E-01 | 1.3525E-01 | -3.9492E-02 | 6.8368E-03 |
| 12 | -0.13984 | -3.3887E-01 | 2.7239E-01 | -1.0232E-01 | 2.6975E-02 | -7.1146E-03 | 1.7793E-03 | -3.0399E-04 |
| 13 | -9.2247 | -2.2122E-01 | 1.9853E-01 | -1.2797E-01 | 5.7031E-02 | -1.7397E-02 | 3.4973E-03 | -4.3933E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.4097E+00 | -1.1832E+00 |
| 3 | 1.2186E+01 | -3.648E+00 |
| 4 | 8.0613E+00 | -2.6714E+00 |
| 5 | 2.8168E+02 | -8.744E+01 |
| 6 | 3.7396E+01 | -7.5968E+00 |
| 7 | -8.319E+00 | 2.5591E+00 |
| 8 | -1.8487E+01 | 3.4794E+00 |
| 9 | -1.9822E-01 | 1.7292E-02 |
| 10 | 9.7786E-04 | -6.2647E-05 |
| 11 | -6.4695E-04 | 2.5768E-05 |
| 12 | 2.8559E-05 | -1.1088E-06 |
| 13 | 3.1226E-05 | -9.5896E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.525 | mm | 0.0141 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.643 | mm | 0.0291 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.99 | mm | 0.16 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -141.794 | mm | 1.13 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.615 | mm | 0.149 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.255 | mm | 0.018 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.892 | mm | 0.0151 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.8 deg | 3.269 | mm | 0.0654 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -20.1803): focal length evidently computed at the 550
  nm 'd line' the patent defines, printed index is the true d-line value (about 1% low).
