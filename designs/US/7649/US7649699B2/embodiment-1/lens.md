# Telephoto lens, 20 elements, 293.99 mm, f/4.14

- lens: US7649699B2/embodiment-1
- source: US7649699B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.99
- f_number: 4.14
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Cemented lens and optical system having
the same". It has 20 elements and one aspheric surface. The focal length is 293.99 mm at f/4.14,
with a half field of 4.21 degrees.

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
- Half field: 4.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.972 | 8.58 | 1.4887 / 70.2 | element 1 |
| 2 | -222.609 | 0.6 | 1.6356 / 22.7 | element 2 |
| 3 | -187.606 | 0.1 | 1.5648 / 20 | element 3, asphere |
| 4 | -207.717 | 0.6 | 1.6356 / 22.7 | element 4 |
| 5 | -178.648 | 0.1 | 1.5648 / 20 | element 5 |
| 6 | -189.59 | 0.15 | air |  |
| 7 | 112.991 | 6.4 | 1.487 / 70.4 | element 6 |
| 8 | 818.071 | 0.1 | 1.5425 / 29 | element 7 |
| 9 | 560.358 | 0.4 | 1.5532 / 39.8 | element 8 |
| 10 | 812.156 | 7.61 | air |  |
| 11 | -220.209 | 3.4 | 1.7534 / 27.5 | element 9 |
| 12 | 422.242 | 0.15 | air |  |
| 13 | 55.406 | 7.65 | 1.487 / 70.4 | element 10 |
| 14 | 158.441 | 11.28 | air |  |
| 15 | 50.781 | 3 | 1.666 / 47 | element 11 |
| 16 | 36.905 | 10.79 | air |  |
| 17 | infinity | 0 | air | stop |
| 18 | infinity | 4 | air |  |
| 19 | 193.99 | 3.72 | 1.7473 / 26.3 | element 12 |
| 20 | -119.286 | 2 | 1.885 / 41 | element 13 |
| 21 | 81.708 | 30.56 | air |  |
| 22 | 82.18 | 1.6 | 1.85 / 23 | element 14 |
| 23 | 32.099 | 6.12 | 1.7304 / 52.4 | element 15 |
| 24 | -108.969 | 0.15 | air |  |
| 25 | infinity | 0 | air |  |
| 26 | 69.749 | 3.65 | 1.872 / 33.5 | element 16 |
| 27 | -114.699 | 1.5 | 1.7735 / 50.3 | element 17 |
| 28 | 28.66 | 9.92 | air |  |
| 29 | -39.991 | 1.5 | 1.7043 / 53.8 | element 18 |
| 30 | 792.944 | 0.82 | air |  |
| 31 | 67.681 | 7.81 | 1.6192 / 34.7 | element 19 |
| 32 | -27.416 | 1.8 | 1.8207 / 45.8 | element 20 |
| 33 | -61.207 | 83.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.42536 | 7.8768E-09 | 2.2046E-12 | 2.8013E-15 | -5.8089E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.99 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 83.95 | mm | 0.336 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.21 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
