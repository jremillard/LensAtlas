# Miniature camera lens, 6 elements, 3.907 mm, f/2.2

- lens: US9285568B2/example-14
- source: US9285568B2
- example: Example 14, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.907
- f_number: 2.2
- half_field_deg: 36.14
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Image pickup lens and image pickup
unit". It has 6 elements and 12 aspheric surfaces. The focal length is 3.907 mm at f/2.2, with a
half field of 36.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1. The patent lists the stop in front of it and prints no distance.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.136 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.933 | 0.496 | 1.5305 / 55.7 | element 1, asphere |
| 2 | 4.037 | 0.04 | air | asphere |
| 3 | 6.059 | 0.854 | 1.618 / 63.4 | element 2, asphere |
| 4 | -2.308 | 0.04 | air | asphere |
| 5 | -37.884 | 0.2 | 1.6504 / 21.54 | element 3, asphere |
| 6 | 2.281 | 0.401 | air | asphere |
| 7 | -3.273 | 0.246 | 1.5305 / 55.7 | element 4, asphere |
| 8 | -6.095 | 0.04 | air | asphere |
| 9 | 3.173 | 0.4 | 1.6504 / 21.54 | element 5, asphere |
| 10 | 10.723 | 0.841 | air | asphere |
| 11 | 2.388 | 0.4 | 1.5305 / 55.7 | element 6, asphere |
| 12 | 1.104 | 0.202 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.407 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.20029 | 1.58284E-02 | -4.55082E-02 | -1.41464E-03 | -1.04681E-02 | 0 |
| 2 | -7.3319 | -2.79061E-03 | -6.9749E-02 | 1.96141E-02 | -1.2513E-02 | 0 |
| 3 | -30 | 5.54474E-02 | -2.43944E-02 | 3.34878E-02 | -1.87054E-02 | 0 |
| 4 | -27.7788 | -3.70267E-02 | 2.55298E-02 | -1.38507E-03 | -2.25657E-02 | 8.72465E-03 |
| 5 | -30 | -6.68899E-02 | -1.30094E-02 | 3.14038E-02 | -1.34841E-02 | 7.16342E-03 |
| 6 | -28.1978 | -1.72864E-02 | -2.18177E-02 | 3.80281E-02 | -1.24714E-02 | 1.92574E-02 |
| 7 | -18.8497 | 1.4037E-02 | -2.57491E-03 | -2.68141E-02 | 1.96981E-02 | -1.59034E-03 |
| 8 | 5.26896 | 2.77977E-03 | 4.2962E-02 | -4.22532E-03 | 7.29221E-04 | -1.61833E-03 |
| 9 | -13.2549 | -3.40847E-02 | 1.98618E-02 | -7.38145E-03 | 2.39789E-03 | -6.22482E-04 |
| 10 | 5.13341 | -1.33327E-02 | -7.97577E-03 | 8.02368E-03 | -2.20548E-03 | 7.68641E-05 |
| 11 | -30 | -2.24658E-01 | 4.97811E-02 | 3.69136E-03 | -3.5221E-03 | 4.61947E-04 |
| 12 | -6.89318 | -1.00075E-01 | 3.0787E-02 | -7.46879E-03 | 1.13968E-03 | -8.97919E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.907 | mm | 0.0156 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
