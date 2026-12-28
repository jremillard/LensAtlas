# Miniature camera lens, 4 elements, 4.041 mm, f/2.88

- lens: US8654242B2/example-17
- source: US8654242B2
- example: Numerical Example 17, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.041
- f_number: 2.88
- half_field_deg: 36.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Single-focus optical system,
image pickup device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.041 mm at f/2.88, with a half field of 36.12 degrees.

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
- Half field: 36.124 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.004 | air | stop |
| 2 | 2.166 | 0.667 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -9.662 | 0.05 | air | asphere |
| 4 | 3.369 | 0.3 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.504 | 0.813 | air | asphere |
| 6 | 88.347 | 0.956 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.435 | 0.559 | air | asphere |
| 8 | 1.709 | 0.528 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.997 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.324 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.30304 | 1.0051E-03 | -8.8779E-04 | -2.367E-03 | 5.6888E-03 | 0 | 0 | 0 |
| 3 | 28.128 | 3.9928E-02 | -4.0265E-02 | 1.0559E-01 | -5.8458E-02 | 0 | 0 | 0 |
| 4 | -19.261 | -3.3015E-02 | -2.368E-02 | 8.6145E-02 | -4.1031E-03 | -3.3236E-02 | 0 | 0 |
| 5 | -3.6779 | -1.3736E-02 | 2.6633E-02 | -2.5386E-02 | 5.1478E-02 | -2.7594E-02 | 0 | 0 |
| 6 | 23.252 | 2.8991E-02 | -1.634E-02 | 1.2472E-02 | -4.3172E-03 | 5.919E-04 | 0 | 0 |
| 7 | -8.2051 | -8.0791E-02 | 6.4742E-02 | -3.6155E-02 | 1.5863E-02 | -3.2747E-03 | 7.7253E-05 | 4.469E-05 |
| 8 | -7.3049 | -1.3561E-01 | 2.9873E-02 | -2.5393E-03 | 5.2932E-04 | -1.921E-04 | 2.0635E-05 | 0 |
| 9 | -3.4495 | -8.815E-02 | 2.9371E-02 | -7.4753E-03 | 1.2352E-03 | -1.141E-04 | 4.3445E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.041 | mm | 0.0162 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.226 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.124 deg | 2.99 | mm | 0.0598 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
