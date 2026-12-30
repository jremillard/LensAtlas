# Zoom lens, 14 elements, 12.1 to 48.4 mm, f/2.85 to 5.03

- lens: US7649693B2/table-7
- source: US7649693B2
- example: Table 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.1 to 48.4
- f_number: 2.85 to 5.03
- half_field_deg: 49.81 to 16.33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pick-up apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 12.1 to 48.4 mm at f/2.85 to 5.03, with a half
field of 49.81 to 16.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d11 | d17 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.1 | 2.85 | 49.81 | 1 | 44.445 | 11.498 | 9.853 | 2 |
| 2 | 24.2 | 3.66 | 30.18 | 25.829 | 16.793 | 9.507 | 13.825 | 11.681 |
| 3 | 48.4 | 5.03 | 16.33 | 52 | 1 | 5.693 | 25.064 | 20.788 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.348 | 4.5 | 1.6968 / 55.46 | element 1 |
| 2 | 373.253 | d2 | air |  |
| 3 | 79.544 | 0.2 | 1.5273 / 42.315 | element 2, asphere |
| 4 | 48.173 | 1.6 | 1.883 / 40.805 | element 3 |
| 5 | 19.849 | 11.44 | air |  |
| 6 | 446.917 | 1.2 | 1.835 / 42.984 | element 4 |
| 7 | 27.807 | 8.962 | air |  |
| 8 | 59.203 | 6 | 1.9229 / 20.884 | element 5 |
| 9 | -196.687 | 1.641 | air |  |
| 10 | -53.186 | 2.927 | 1.7725 / 49.624 | element 6 |
| 11 | -200.818 | d11 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | 24.772 | 6 | 1.4875 / 70.441 | element 7, asphere |
| 14 | -37.719 | 1 | air | asphere |
| 15 | 27.651 | 6 | 1.497 / 81.608 | element 8 |
| 16 | -319.491 | 1 | 1.834 / 37.345 | element 9 |
| 17 | 22.57 | d17 | air |  |
| 18 | 18.223 | 6.888 | 1.5247 / 56.238 | element 10, asphere |
| 19 | -26.379 | 0.8 | air | asphere |
| 20 | -50.637 | 1.2 | 1.883 / 40.805 | element 11 |
| 21 | 15 | 6.84 | 1.4875 / 70.441 | element 12 |
| 22 | -35.587 | d22 | air |  |
| 23 | -19.062 | 1.2 | 1.8042 / 46.503 | element 13 |
| 24 | -80 | 0.5 | air |  |
| 25 | 55.153 | 3 | 1.8467 / 23.785 | element 14, asphere |
| 26 | -253.322 | d26 | air |  |
| 27 | infinity | 2 | 1.5168 / 64.198 | prism, filter or cover glass |
| 28 | infinity | 2 | 1.5523 / 63.424 | prism, filter or cover glass |
| 29 | infinity | 1 | air |  |
| 30 | infinity | 0.5 | 1.5567 / 58.649 | prism, filter or cover glass |
| 31 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.02E-05 | -8.79E-09 | 1.03E-11 | -3.46E-15 |
| 13 | 0 | -1.22E-05 | 1.66E-08 | -2.43E-10 | 1.31E-12 |
| 14 | 0 | 7.35E-06 | 2.51E-08 | -2.59E-10 | 1.48E-12 |
| 18 | 0 | -7.12E-06 | -2.49E-08 | 4.13E-11 | -5.99E-13 |
| 19 | 0 | 1.94E-05 | -7.46E-09 | 7.91E-12 | 9.22E-14 |
| 25 | 0 | -1.66E-06 | 2.72E-08 | -2.26E-10 | 7.31E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.1 | mm | 0.0484 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.0165 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 24.2 | mm | 0.0968 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0128 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 48.4 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.218 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
