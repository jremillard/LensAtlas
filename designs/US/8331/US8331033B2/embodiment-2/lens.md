# Zoom lens, 6 elements, 3.754 to 10.699 mm, f/3.2 to 5.2

- lens: US8331033B2/embodiment-2
- source: US8331033B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.754 to 10.699
- f_number: 3.2 to 5.2
- half_field_deg: 41.23 to 14.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and image pickup apparatus
provided with the same". It has 6 elements and 12 aspheric surfaces. The focal length is 3.754 to
10.699 mm at f/3.2 to 5.2, with a half field of 41.23 to 14.73 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.754 | 3.2 | 41.23235 | 2.6584 | 4.35777 | 1.38855 |
| 2 | 6.0422 | 4.4451 | 25.3022 | 0.72395 | 4.06276 | 3.61801 |
| 3 | 10.699 | 5.2 | 14.73385 | 0.75945 | 0.9075 | 6.73777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.6233 | 0.55 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 4.3538 | d2 | air | asphere |
| 3 | 4.7889 | 0.8271 | 1.63493 / 23.89 | element 2, asphere |
| 4 | 10.0506 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.1627 | 1.2014 | 1.53071 / 55.67 | element 3, asphere |
| 7 | -4.5237 | 0.2 | air | asphere |
| 8 | -22.7535 | 0.5 | 1.63493 / 23.89 | element 4, asphere |
| 9 | 2.6428 | 0.2018 | air | asphere |
| 10 | 2.2752 | 0.8843 | 1.53071 / 55.67 | element 5, asphere |
| 11 | 1.8986 | d11 | air | asphere |
| 12 | 43.0787 | 1.5853 | 1.63493 / 23.89 | element 6, asphere |
| 13 | -8.6832 | 0.8454 | air | asphere |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -5 | -3.505E-04 | -2.9877E-05 | 1.2697E-06 |
| 2 | -2.2356 | 2.3132E-03 | -1.3396E-04 | 3.2976E-06 |
| 3 | -5 | 3.9494E-03 | -7.5246E-04 | 1.2324E-04 |
| 4 | -5 | -6.9865E-04 | -3.5969E-04 | 1.3333E-04 |
| 6 | -0.9253 | 7.7157E-03 | 1.4966E-03 | 3.696E-04 |
| 7 | -3.833 | 3.2496E-02 | -7.6552E-03 | 3.3221E-04 |
| 8 | 5 | 5.2474E-02 | -1.464E-02 | -1.7927E-03 |
| 9 | -1.1017 | 5.8179E-02 | 1.0094E-02 | -3.1682E-03 |
| 10 | -1.1413 | -2.8077E-03 | 7.8721E-03 | -7.6138E-04 |
| 11 | -3.0502 | 2.4355E-02 | -1.0338E-02 | 2.0293E-03 |
| 12 | -5 | -3.0138E-03 | 8.8735E-04 | -2.0557E-05 |
| 13 | 2.9075 | -2.3112E-03 | 6.1173E-04 | 3.0823E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.754 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.23235 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.5092 | mm | 0.00604 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 6.0422 | mm | 0.0242 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.3022 deg, position 2 | 2.9 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.5092 | mm | 0.00604 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 10.699 | mm | 0.0428 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.73385 deg, position 3 | 2.9 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.5092 | mm | 0.00604 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens with wide-angle, middle and telephoto positions, focused at infinity. The printed BF is
  the sum of the printed distances to the design image plane (plate as t/n), which differs from the
  paraxial focus by up to 0.14 mm.
- **Doubtful value** `bf_1` (calculated 1.54052): the patent means something else, or the number is
  misprinted.
- **Doubtful value** `bf_2` (calculated 1.46556): printed BF 1.5092 is the sum of the printed
  distances to the design image plane; the paraxial focus is 1.4656.
- **Doubtful value** `bf_3` (calculated 1.38961): printed BF 1.5092 is the sum of the printed
  distances to the design image plane; the paraxial focus is 1.3896.
