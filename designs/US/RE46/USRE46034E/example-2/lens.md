# Miniature camera lens, 5 elements, 3.899 mm, f/2.8

- lens: USRE46034E/example-2
- source: USRE46034E
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.899
- f_number: 2.8
- half_field_deg: 32.67
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
9 aspheric surfaces. The focal length is 3.899 mm at f/2.8, with a half field of 32.67 degrees.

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
- Half field: 32.67 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.604 | 0.55 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -8.437 | 0.15 | air | asphere |
| 4 | -3.456 | 0.3 | 1.6142 / 26 | element 2 |
| 5 | -18.051 | 0.28 | air | asphere |
| 6 | -1.948 | 0.28 | 1.585 / 29 | element 3, asphere |
| 7 | -4.589 | 0.3 | air | asphere |
| 8 | 3.916 | 0.8 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -1.597 | 0.25 | air | asphere |
| 10 | -2.618 | 0.33 | 1.5247 / 56.2 | element 5, asphere |
| 11 | 3.256 | 0.3 | air | asphere |
| 12 | infinity | 0.15 | 1.51633 / 64.12 |  |
| 13 | infinity | 1.0397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1439472 | 2.032875E-02 | -1.399217E-02 | 0 | 0 |
| 3 | 1.913498 | 4.854973E-03 | -1.585207E-02 | 0 | 0 |
| 5 | 252.1344 | -2.59141E-02 | 3.798179E-03 | 0 | 0 |
| 6 | -3.165513 | -7.669636E-03 | -4.014852E-02 | 5.980691E-03 | 3.235352E-02 |
| 7 | -3.8038 | 1.097028E-03 | 1.770991E-02 | 1.736123E-02 | 1.453023E-02 |
| 8 | -56.18736 | -3.829839E-02 | -1.530875E-02 | -3.059261E-03 | 4.242948E-04 |
| 9 | 0.08069668 | 1.050962E-01 | -4.000834E-02 | 1.262215E-02 | -9.911318E-05 |
| 10 | 2.019736 | 4.417573E-02 | -3.888932E-02 | 1.333875E-02 | -4.117009E-03 |
| 11 | 0.8429077 | -9.283294E-02 | 9.981823E-03 | -1.869262E-03 | -4.558872E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.899 | mm | 0.0156 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
