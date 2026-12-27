# Zoom lens, 13 elements, 4.647 to 43.654 mm, f/3.09 to 5.98

- lens: US8542446B2/embodiment-4
- source: US8542446B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.647 to 43.654
- f_number: 3.09 to 5.98
- half_field_deg: 41.54 to 20.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 13 elements and 9 aspheric surfaces. The focal length is 4.647 to 43.654 mm at f/3.09 to
5.98, with a half field of 41.54 to 20.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6466 | 3.08881 | 41.5422 | 0.3 | 16.4289 | 1.0129 | 2.4853 | 4.7679 | 0.779364 |
| 2 | 14.2428 | 4.92645 | 20.7711 | 7.6536 | 6.07 | 6.9323 | 3.9951 | 4.5287 | 0.751535 |
| 3 | 43.6536 | 5.98483 | 20.7711 | 17.95 | 0.9031 | 10.8336 | 5.9037 | 2.6676 | 0.738896 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.3493 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 21.4775 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 21.4775 | 2.038 | 1.497 / 81.6 | element 3 |
| 4 | 147.0718 | 0.15 | air |  |
| 5 | 26.4904 | 1.6186 | 1.7725 / 49.6 | element 4 |
| 6 | 130.7019 | d6 | air |  |
| 7 | 57.01 | 0.3 | 1.84973 / 40.6 | element 5, asphere |
| 8 | 5.4504 | 3.0783 | air | asphere |
| 9 | -17.3738 | 0.4 | 1.772 / 50 | element 6, asphere |
| 10 | 41.7644 | 0.1501 | air |  |
| 11 | 15.4889 | 1.198 | 1.94595 / 18 | element 7 |
| 12 | -395.3034 | d12 | air |  |
| 13 | 5.0726 | 1.8732 | 1.51776 / 69.9 | element 8, asphere |
| 14 | -14.5216 | 0.2909 | air | asphere |
| 15 | 7.309 | 1.1464 | 1.6968 / 55.5 | element 9 |
| 16 | -66.8249 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -66.8249 | 0.3 | 1.684 / 31.3 | element 11 |
| 18 | 3.8759 | 0.5 | air | asphere |
| 19 | infinity | d19 | air | stop |
| 20 | 12.6381 | 0.5 | 1.684 / 31.3 | element 12, asphere |
| 21 | 8.9393 | d21 | air |  |
| 22 | 26.9666 | 1.6864 | 1.58332 / 59.1 | element 13, asphere |
| 23 | -17.1298 | d23 | air | asphere |
| 24 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 7 | 0 | -8.94401E-04 | 6.21567E-05 | -1.98151E-06 | 2.99161E-08 | -1.77821E-10 | 0 |
| 8 | 0 | -1.0603E-03 | 2.36965E-05 | 1.64213E-06 | -5.56501E-08 | -1.14121E-09 | 0 |
| 9 | 0 | 5.29698E-05 | -3.6882E-06 | 3.32156E-07 | -6.16745E-09 | 0 | 0 |
| 13 | 0 | -7.42045E-04 | -9.81495E-06 | -1.14627E-05 | 2.41648E-06 | -2.74102E-07 | 1.22994E-08 |
| 14 | 0 | 6.07823E-04 | -6.47865E-05 | 4.56339E-06 | -2.28093E-07 | -1.28148E-08 | 3.13084E-09 |
| 18 | 0 | 1.9016E-04 | 8.06372E-05 | 5.0236E-06 | -1.29991E-06 | 0 | 0 |
| 20 | 0 | -3.85673E-04 | 1.93928E-05 | -8.2395E-07 | 4.98393E-09 | 0 | 0 |
| 22 | 0 | 1.33733E-03 | -8.4085E-05 | 5.2102E-06 | -1.89946E-07 | 2.92945E-09 | 0 |
| 23 | 0 | 1.25012E-03 | -9.34022E-05 | 5.55813E-06 | -2.00544E-07 | 3.06426E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6466 | mm | 0.0186 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.77933 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.5422 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 14.2428 | mm | 0.057 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.75151 | mm | 0.00712 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 43.6536 | mm | 0.175 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7392 | mm | 0.0218 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
