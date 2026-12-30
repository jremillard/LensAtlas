# Wide-angle lens, 14 elements, 20 mm, f/4.03

- lens: US7715121B2/embodiment-3
- source: US7715121B2
- example: Third Numerical Embodiment, in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 4.03
- half_field_deg: 56.3
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens with a large picture circle by Canon from the patent "Optical system and optical
apparatus including optical system". It has 14 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.064 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 29.0913 | 5.7 | air |  |
| 3 | 49.066 | 3.5 | 1.58313 / 59.4 | element 2 |
| 4 | 16.9033 | 8.38 | air | asphere |
| 5 | 68.06 | 5.83 | 1.60342 / 38.0 | element 3 |
| 6 | -85.1111 | 0.2 | air |  |
| 7 | -143.0751 | 1.8 | 1.49700 / 81.5 | element 4 |
| 8 | 14.6351 | 4.82 | air |  |
| 9 | 103.3094 | 4.24 | 1.69895 / 30.1 | element 5 |
| 10 | -59.1749 | 1.29 | air |  |
| 11 | -24.1421 | 1.2 | 1.60311 / 60.6 | element 6 |
| 12 | -265.1757 | 0.2 | air |  |
| 13 | 34.6845 | 9.83 | 1.62588 / 35.7 | element 7 |
| 14 | -33.5764 | 4.43 | air |  |
| 15 | infinity | 2.19 | air | stop |
| 16 | -38.7928 | 1 | 1.83481 / 42.7 | element 8 |
| 17 | 52.2167 | 0.2 | air |  |
| 18 | 18.2633 | 2.82 | 1.59270 / 35.3 | element 9 |
| 19 | -70.9081 | 0.2 | air |  |
| 20 | 34.9432 | 1 | 1.83400 / 37.2 | element 10 |
| 21 | 11.3993 | 5.95 | 1.49700 / 81.5 | element 11 |
| 22 | -19.1964 | 1.97 | air |  |
| 23 | -13.1581 | 1.2 | 1.83400 / 37.2 | element 12 |
| 24 | -164.6546 | 0.15 | air |  |
| 25 | 105.7267 | 8.63 | 1.49700 / 81.5 | element 13 |
| 26 | -16.9574 | 0.15 | air |  |
| 27 | -61.8572 | 5 | 1.58313 / 59.4 | element 14 |
| 28 | -26.8314 | 52.71 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.49052 | -1.98717E-05 | -5.91439E-09 | -3.86113E-11 | 1.98139E-14 |
| 28 | 0 | 1.45989E-05 | 2.1162E-08 | 3.28508E-11 | 3.79819E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | lens table of Third Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 of the table is the aspheric face. The table of aspheric terms names it surface 6, and
  surface 28 is named 32, the numbers of the second embodiment: the terms belong to the starred
  surfaces 4 and 28.
- The table was read by an AI from the text of the patent and traced before it was taken.
