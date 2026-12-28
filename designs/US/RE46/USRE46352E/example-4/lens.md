# Miniature camera lens, 5 elements, 5.977 mm, f/3

- lens: USRE46352E/example-4
- source: USRE46352E
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.977
- f_number: 3
- half_field_deg: 32.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and
9 aspheric surfaces. The focal length is 5.977 mm at f/3, with a half field of 32.88 degrees.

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
- Half field: 32.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.758 | 0.53427 | 1.5346 / 56.3 | element 1, asphere |
| 3 | 59.9873 | 0.08287 | air | asphere |
| 4 | 9.8172 | 0.3 | 1.6142 / 26 | element 2, asphere |
| 5 | 2.2598 | 0.49985 | air |  |
| 6 | 4.6361 | 0.60038 | 1.5346 / 56.3 | element 3, asphere |
| 7 | 8.0048 | 0.61367 | air | asphere |
| 8 | -1.6178 | 0.47743 | 1.5346 / 56.3 | element 4, asphere |
| 9 | -1.5926 | 0.46474 | air | asphere |
| 10 | 4.0915 | 0.8981 | 1.5346 / 56.3 | element 5, asphere |
| 11 | 2.4733 | 0.9 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.12 |  |
| 13 | infinity | 0.92015 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.3152569E-03 | 1.31733E-02 | 7.7191632E-04 | 0 | 0 | 0 | 0 |
| 3 | 0 | 3.231958E-02 | 2.8036656E-02 | -3.2979603E-02 | 0 | 0 | 0 | 0 |
| 4 | 0 | 2.8140071E-02 | 9.5468218E-03 | -3.4624463E-02 | 0 | 0 | 0 | 0 |
| 6 | 0 | -3.7529209E-02 | -1.5021746E-02 | 1.0801104E-02 | -8.6227102E-03 | 0 | 0 | 0 |
| 7 | 0 | -3.1957513E-02 | -1.7064039E-02 | -2.1703745E-03 | -6.0001032E-03 | 0 | 0 | 0 |
| 8 | 0 | 8.2909571E-02 | -8.4515903E-02 | 6.764526E-02 | -3.3427795E-02 | 0 | 0 | 0 |
| 9 | -0.7406305 | 4.984731E-02 | -2.2906063E-02 | 1.8211377E-02 | -5.1316845E-03 | 4.6696366E-04 | 0 | 0 |
| 10 | 0 | -8.1469036E-02 | 3.1668591E-02 | -8.2919297E-03 | 8.3175228E-04 | 1.3683655E-04 | -4.2038213E-05 | 2.8326573E-06 |
| 11 | -10.88218 | -3.7826192E-02 | 1.2120123E-02 | -3.4424448E-03 | 6.054193E-04 | -6.3639649E-05 | 3.8587184E-06 | -1.2352911E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.977 | mm | 0.0239 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
