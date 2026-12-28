# Camera lens, 20 elements, 97.23 mm, f/2.88

- lens: US12554178B2/example-4
- source: US12554178B2
- example: Numerical Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 97.23
- f_number: 2.88
- half_field_deg: 12.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and apparatus having the
same". It has 20 elements and 4 aspheric surfaces. The focal length is 97.23 mm at f/2.88, with a
half field of 12.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -87.304 | 1.89 | 1.90018 / 37.5 | element 1 |
| 2 | 31.676 | 14.23 | 1.65589 / 33.4 | element 2 |
| 3 | -88.869 | 0.1 | air |  |
| 4 | 200.218 | 4.12 | 1.84891 / 24 | element 3 |
| 5 | -176.528 | 6.83 | air |  |
| 6 | 60.718 | 9.67 | 1.49674 / 81.7 | element 4 |
| 7 | -52.644 | -0.03 | air |  |
| 8 | -119.201 | 1.81 | 1.65882 / 33.2 | element 5 |
| 9 | 37.467 | 3.04 | air |  |
| 10 | 102.722 | 1.78 | 1.84676 / 23.8 | element 6 |
| 11 | 49.442 | 5.65 | 1.62499 / 64.4 | element 7 |
| 12 | -314.146 | 0.2 | air |  |
| 13 | 40.889 | 6.4 | 1.73134 / 54.5 | element 8 |
| 14 | -247.204 | 2.82 | air |  |
| 15 | infinity | 3.63 | air | stop |
| 16 | -108.719 | 0.79 | 1.9006 / 37.4 | element 9 |
| 17 | 39.919 | 3.05 | air |  |
| 18 | -533.007 | 1.22 | 1.91521 / 32.1 | element 10 |
| 19 | 36.279 | 5.43 | 1.92286 / 18.9 | element 11 |
| 20 | -171.574 | 18.25 | air |  |
| 21 | 89.651 | 1.69 | 1.92292 / 19.3 | element 12 |
| 22 | 44.378 | 2.87 | air |  |
| 23 | 103.849 | 4.96 | 1.58313 / 59.4 | element 13, asphere |
| 24 | -65.886 | 1.49 | air | asphere |
| 25 | 124.749 | 5.76 | 1.73746 / 53.9 | element 14 |
| 26 | -51.253 | 9.98 | air |  |
| 27 | -377.683 | 4.47 | 1.90053 / 37.4 | element 15 |
| 28 | 51.355 | 7.26 | 1.60145 / 39 | element 16 |
| 29 | -33.786 | 1.61 | air |  |
| 30 | -40.284 | 1.19 | 1.58313 / 59.4 | element 17, asphere |
| 31 | 33.956 | 7.79 | air | asphere |
| 32 | -26.018 | 7.46 | 1.81625 / 46.6 | element 18 |
| 33 | -53.874 | -0.06 | air |  |
| 34 | 62.385 | 5.92 | 1.4967 / 81.9 | element 19 |
| 35 | -118.74 | 6.71 | air |  |
| 36 | 735.319 | 1.83 | 1.70004 / 30.1 | element 20 |
| 37 | 112.303 | 14.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 1.42671E-06 | 4.18018E-09 | 1.15895E-12 | 5.19331E-15 |
| 24 | 0 | 1.75596E-06 | 4.29665E-09 | -3.88295E-12 | 1.80763E-14 |
| 30 | 0 | -8.56454E-06 | 7.60633E-08 | -3.68738E-10 | 5.42586E-13 |
| 31 | 0 | -6.48869E-06 | 7.22512E-08 | -3.07607E-10 | 4.08475E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 97.23 | mm | 0.389 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.71 | mm | 0.0588 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.54 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
