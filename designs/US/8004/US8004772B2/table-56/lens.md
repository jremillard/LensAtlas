# Zoom lens, 6 elements, 5.201 to 29.507 mm, f/3.08 to 7.77

- lens: US8004772B2/table-56
- source: US8004772B2
- example: Table 56, TABLE-US-00056 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.201 to 29.507
- f_number: 3.08 to 7.77
- half_field_deg: 37.37 to 7.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 5.201 to 29.507 mm at f/3.08 to 7.77,
with a half field of 37.37 to 7.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.201 | 3.08108 | 37.3653 | 13.9022 | 2.636 | 4.816 | 0.415767 |
| 2 | 12.0508 | 5.36923 | 17.8273 | 5.5477 | 13.4442 | 2.256 | 0.341158 |
| 3 | 29.5073 | 7.77372 | 7.4457 | 0.2 | 31.5289 | 2.6861 | 0.366206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.42244 | 1.06 | 1.8528 / 39 | element 1 |
| 2 | 5.32451 | 1.504 | air | asphere |
| 3 | 8.65227 | 1.75 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 14.381 | d4 | air |  |
| 5 | 4.27762 | 2.5 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -494.4294 | 0.4 | 1.80518 / 25.5 | element 4 |
| 7 | 3.70655 | 0.4769 | air |  |
| 8 | 17.62745 | 1.1441 | 1.7725 / 49.6 | element 5 |
| 9 | -16.77307 | 0.3 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 46.41221 | 1.334 | 1.68863 / 52.8 | element 6, asphere |
| 12 | -19.53072 | d12 | air | asphere |
| 13 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.02588 | 1.00837E-03 | -1.35772E-05 | -2.98948E-06 | 2.92183E-07 | -9.57272E-09 | 1.06236E-10 |
| 3 | 0 | 3.49391E-04 | -3.31939E-06 | -2.26288E-06 | 1.85846E-07 | -5.62099E-09 | 5.85455E-11 |
| 5 | -0.228466 | -3.11847E-04 | -9.62733E-06 | -9.01185E-08 | 1.56445E-08 | 0 | 0 |
| 11 | 0 | -8.40972E-04 | 8.55587E-05 | -5.50326E-06 | 9.49363E-08 | 1.9204E-09 | 0 |
| 12 | 0 | -8.48616E-04 | 5.97906E-05 | -1.72782E-06 | -1.09232E-07 | 5.79395E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.201 | mm | 0.0208 | printed | TABLE-US-00056 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.41574 | mm | 0.006 | printed | TABLE-US-00056 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3653 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00056 or the text next to it |
| f_2 | focal length | position 2 | 12.0508 | mm | 0.0482 | printed | TABLE-US-00056 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.34122 | mm | 0.00603 | printed | TABLE-US-00056 or the text next to it |
| f_3 | focal length | position 3 | 29.5073 | mm | 0.118 | printed | TABLE-US-00056 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.36643 | mm | 0.0148 | printed | TABLE-US-00056 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
