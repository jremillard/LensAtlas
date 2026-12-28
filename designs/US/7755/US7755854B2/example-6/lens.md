# Miniature camera lens, 4 elements, 5.65 mm, f/2.88

- lens: US7755854B2/example-6
- source: US7755854B2
- example: Example 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.65
- f_number: 2.88
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 5.65 mm at f/2.88, with a half field of 31.9 degrees.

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
- Half field: 31.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 2.032 | 1.17 | 1.48749 / 70.2 | element 1, asphere |
| 3 | -19.387 | 0.07 | air | asphere |
| 4 | 7.124 | 0.4 | 1.607 / 27 | element 2, asphere |
| 5 | 2.859 | 0.89 | air | asphere |
| 6 | -4.305 | 1.34 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.347 | 0.2 | air | asphere |
| 8 | -11.786 | 0.65 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.608 | 0.8 | air | asphere |
| 10 | infinity | 0.1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.750527 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.67766 | 4.6248E-03 | 2.462E-03 | -4.2156E-03 | 0 | 0 |
| 3 | -30 | -2.2218E-02 | -2.1619E-02 | 4.8043E-03 | 0 | 0 |
| 4 | 6.2524 | -2.018E-02 | -3.0889E-02 | 1.4047E-02 | 0 | 0 |
| 5 | 2.5869 | -3.4472E-03 | -1.3727E-02 | 4.1297E-03 | 2.5964E-03 | 0 |
| 6 | 7.2372 | 6.2576E-03 | -1.4484E-02 | 7.5804E-03 | -2.2132E-03 | 0 |
| 7 | -4.135 | -3.7854E-02 | 9.9163E-03 | -3.5426E-03 | 1.4842E-03 | -2.0334E-04 |
| 8 | 17.963 | -5.0098E-02 | 8.7482E-03 | 9.5236E-04 | -3.0031E-04 | 1.8034E-05 |
| 9 | -8.6658 | -4.3034E-02 | 9.5044E-03 | -1.5622E-03 | 1.3987E-04 | -5.0714E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.65 | mm | 0.0226 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.75 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.9 deg | 3.565 | mm | 0.0713 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
