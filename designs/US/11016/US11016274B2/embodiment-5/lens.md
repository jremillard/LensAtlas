# Wide-angle lens, 13 elements, 16.04 mm, f/1.83

- lens: US11016274B2/embodiment-5
- source: US11016274B2
- example: Numerical Embodiment 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.04
- f_number: 1.83
- half_field_deg: 53.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Fixed focal length lens and image
pickup apparatus". It has 13 elements and 5 aspheric surfaces. The focal length is 16.04 mm at
f/1.83, with a half field of 53.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 786.437 | 2.32 | 1.58913 / 61.1 | element 1, asphere |
| 2 | 23.317 | 15.33 | air | asphere |
| 3 | 71.543 | 1.88 | 1.9027 / 31 | element 2 |
| 4 | 27.499 | 9.4 | air | asphere |
| 5 | -43.005 | 1.55 | 1.59522 / 67.7 | element 3 |
| 6 | 48.162 | 8.83 | 1.83481 / 42.7 | element 4 |
| 7 | -77.046 | 0.98 | air |  |
| 8 | 54.835 | 5.79 | 1.9027 / 31 | element 5, asphere |
| 9 | -95.058 | 2.21 | air |  |
| 10 | 3175.719 | 3.83 | 1.79952 / 42.2 | element 6 |
| 11 | -46.62 | 1.5 | 1.51742 / 52.4 | element 7 |
| 12 | 19.625 | 4.05 | air |  |
| 13 | -76.613 | 2.15 | 1.53172 / 48.8 | element 8 |
| 14 | 76.613 | 0.2 | air |  |
| 15 | 22.214 | 7.76 | 1.497 / 81.5 | element 9 |
| 16 | -32.303 | 1.31 | air |  |
| 17 | infinity | 2 | air | stop |
| 18 | -49.363 | 6.36 | 1.497 / 81.5 | element 10 |
| 19 | -13.786 | 1.28 | 1.8919 / 37.1 | element 11 |
| 20 | -211.156 | 0.19 | air |  |
| 21 | 39.341 | 11.42 | 1.497 / 81.5 | element 12 |
| 22 | -22.949 | 0.2 | air |  |
| 23 | 4718.395 | 4.46 | 1.51633 / 64.1 | element 13, asphere |
| 24 | -46.591 | 38.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.99992E-04 | 1.67796E-05 | -2.20331E-06 | 5.86457E-09 | 5.15079E-09 | -2.15196E-10 | 4.65403E-12 |
| 2 | 0 | 7.84002E-04 | -3.71091E-05 | 6.90148E-06 | -8.73918E-07 | 5.32361E-08 | -9.88783E-10 | -8.15822E-11 |
| 4 | -1.02116 | 0 | 1.9902E-05 | 0 | 9.13097E-08 | 0 | -4.19364E-10 | 0 |
| 8 | -2.76235 | 8.9451E-05 | -4.54952E-05 | 1.31633E-05 | -1.97684E-06 | 1.0273E-07 | 1.19439E-08 | -2.07058E-09 |
| 23 | -341516000 | 0 | -2.11548E-05 | 0 | 1.49873E-08 | 0 | -1.43662E-09 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.08763E-13 | 2.13928E-15 | -2.41298E-17 | 6.95942E-19 | 4.42912E-20 | -3.50094E-21 | 5.70796E-23 |
| 2 | 2.232E-12 | 3.88751E-13 | -2.89392E-14 | 9.52296E-16 | -3.68758E-17 | 1.41849E-18 | -2.10976E-20 |
| 4 | 4.19927E-12 | 0 | -8.52278E-15 | 0 | 0 | 0 | 0 |
| 8 | 7.4203E-11 | 7.301E-12 | -1.01709E-12 | 6.91457E-14 | -3.60216E-15 | 1.28874E-16 | -2.09629E-18 |
| 23 | 2.15496E-11 | 0 | -1.81946E-13 | 0 | 7.76009E-16 | 0 | -1.34321E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.04 | mm | 0.0642 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.8 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 53.45 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
