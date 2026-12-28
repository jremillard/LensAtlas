# Miniature camera lens, 4 elements, 4.72 mm, f/2.88

- lens: US7755854B2/example-5
- source: US7755854B2
- example: Example 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.72
- f_number: 2.88
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length
is 4.72 mm at f/2.88, with a half field of 31.3 degrees.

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
- Half field: 31.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | 3.822 | 1.06 | 1.5318 / 56 | element 1, asphere |
| 3 | -2.071 | 0.1 | air | asphere |
| 4 | -29.044 | 0.63 | 1.583 / 30 | element 2, asphere |
| 5 | 2.04 | 0.68 | air | asphere |
| 6 | -7.149 | 1.26 | 1.5318 / 56 | element 3, asphere |
| 7 | -1.227 | 0.38 | air | asphere |
| 8 | -7.023 | 0.68 | 1.5318 / 56 | element 4, asphere |
| 9 | 1.627 | 0.6 | air | asphere |
| 10 | infinity | 0.1 | 1.51633 / 64.1 |  |
| 11 | infinity | 0.662063 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -3.4949 | -2.7265E-02 | -8.0901E-03 | -1.8398E-02 | 0 | 0 |
| 3 | 1.2544 | 1.9408E-02 | -3.1462E-03 | -1.2257E-03 | 0 | 0 |
| 4 | -30 | -4.211E-02 | 2.6408E-02 | -6.5263E-03 | 0 | 0 |
| 5 | -1.3795 | -4.0606E-02 | 3.2862E-02 | -8.6644E-03 | 5.3612E-04 | 0 |
| 6 | 12.365 | 8.7935E-04 | -4.2756E-03 | 8.6776E-03 | -1.3188E-03 | 0 |
| 7 | -3.1998 | -5.8806E-02 | 2.0091E-02 | -5.2578E-03 | 1.4915E-03 | -1.0283E-04 |
| 8 | 10.446 | -5.2947E-02 | 2.0092E-02 | -1.2725E-03 | -6.685E-04 | 1.1134E-04 |
| 9 | -8.5214 | -5.1091E-02 | 1.4225E-02 | -2.6284E-03 | 2.4652E-04 | -1.0162E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.72 | mm | 0.0189 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.66 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.3 deg | 2.835 | mm | 0.0567 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
