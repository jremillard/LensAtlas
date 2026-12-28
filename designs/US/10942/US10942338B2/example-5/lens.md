# Wide-angle lens, 5 elements, 1.88 mm, f/2.3

- lens: US10942338B2/example-5
- source: US10942338B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.3
- half_field_deg: 55.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 1.88 mm at f/2.3, with a half field of 55.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -50047.73 | 0.2565 | 1.535 / 55.66 | element 1, asphere |
| 2 | 4.4995 | 0.4798 | air | asphere |
| 3 | infinity | 0.0632 | air | stop |
| 4 | infinity | 0.5979 | 1.544 / 55.86 | element 2, asphere |
| 5 | -1.2085 | 0.0663 | air | asphere |
| 6 | 3.2109 | 0.236 | 1.661 / 20.37 | element 3, asphere |
| 7 | 1.8214 | 0.2503 | air | asphere |
| 8 | -3.3776 | 0.8368 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.6513 | 0.159 | air | asphere |
| 10 | 2.5933 | 0.4123 | 1.661 / 20.37 | element 5, asphere |
| 11 | 0.6901 | 0.2919 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5853 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.07815E-01 | -3.226339E-01 | 2.37613E-01 | -5.694602E-02 | -6.401284E-02 | 2.631158E-02 | 0 |
| 2 | 0 | 5.527471E-01 | 2.47307E-01 | -2.801267E+00 | 8.432161E+00 | -1.189825E+01 | 6.288743E+00 | 0 |
| 4 | 0 | -1.257794E-01 | -2.964644E-01 | 3.783289E-01 | -4.967681E+00 | -1.75509E-11 | 0 | 0 |
| 5 | 0 | -3.310723E-02 | -4.265178E-01 | 1.938538E+00 | -7.472022E+00 | 1.335492E+01 | -1.773782E+01 | 9.567404E+00 |
| 6 | 0 | -2.474569E-01 | -1.491749E-01 | 9.354945E-01 | -2.442175E+00 | 2.869132E+00 | -1.633924E+00 | 0 |
| 7 | 0 | -2.226701E-01 | 4.741521E-02 | 3.228709E-03 | -9.019716E-02 | 2.592506E-02 | -9.325691E-03 | 0 |
| 8 | 0 | 2.040155E-01 | -3.04032E-02 | -2.263929E-02 | -4.059439E-04 | -3.153476E-03 | 9.700197E-03 | -1.619099E-03 |
| 9 | -2.983373 | -1.33991E-01 | 5.422087E-02 | 3.137722E-02 | 2.35375E-02 | -1.080218E-03 | -3.082856E-03 | -1.519205E-03 |
| 10 | 0 | -2.183616E-01 | -3.910626E-03 | 8.975682E-03 | -3.161193E-03 | -2.177761E-03 | 6.200943E-04 | 3.987865E-04 |
| 11 | -5.217413 | -1.005765E-01 | 2.381574E-02 | -2.402281E-03 | -8.905137E-04 | 1.723331E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 55.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
