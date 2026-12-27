# Miniature camera lens, 6 elements, 3.754 mm, f/3.2

- lens: US8331033B2/embodiment-2
- source: US8331033B2
- example: Numerical Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.754
- f_number: 3.2
- half_field_deg: 41.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Zoom optical system and image pickup
apparatus provided with the same". It has 6 elements and 12 aspheric surfaces. The focal length is
3.754 mm at f/3.2, with a half field of 41.23 degrees.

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
- Half field: 41.23235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.6233 | 0.55 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 4.3538 | 2.6584 | air | asphere |
| 3 | 4.7889 | 0.8271 | 1.63493 / 23.89 | element 2, asphere |
| 4 | 10.0506 | 4.35777 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.1627 | 1.2014 | 1.53071 / 55.67 | element 3, asphere |
| 7 | -4.5237 | 0.2 | air | asphere |
| 8 | -22.7535 | 0.5 | 1.63493 / 23.89 | element 4, asphere |
| 9 | 2.6428 | 0.2018 | air | asphere |
| 10 | 2.2752 | 0.8843 | 1.53071 / 55.67 | element 5, asphere |
| 11 | 1.8986 | 1.38855 | air | asphere |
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
| f | focal length |  | 3.754 | mm | 0.015 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.5092 | mm | 0.00604 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.23235 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.54052). The patent means something else, or the number was misread.
