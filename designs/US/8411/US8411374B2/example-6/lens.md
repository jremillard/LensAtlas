# Miniature camera lens, 5 elements, 4.84 mm

- lens: US8411374B2/example-6
- source: US8411374B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 1.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.84 mm.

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
- Field: image heights up to 3.64.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.43 | air | stop |
| 2 | 2.459 | 0.84 | 1.53368 / 55.9 | element 1, asphere |
| 3 | 4712.133 | 0.1 | air | asphere |
| 4 | 5.241 | 0.35 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 2.189 | 0.44 | air | asphere |
| 6 | 11.914 | 0.76 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -7.676 | 0.41 | air | asphere |
| 8 | -2.964 | 0.9 | 1.53368 / 55.9 | element 4, asphere |
| 9 | -1.394 | 0.79 | air | asphere |
| 10 | -10.576 | 0.48 | 1.53368 / 55.9 | element 5, asphere |
| 11 | 2.263 | 0.63 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.128 | 8.70732E-03 | -2.89988E-03 | 1.39157E-03 | 0 | 0 |
| 3 | -57993359.91 | 1.13786E-02 | -8.20423E-04 | -4.10777E-03 | 0 | 0 |
| 4 | -31.654 | -2.05727E-02 | 5.21056E-03 | -7.92488E-03 | -3.84174E-04 | 0 |
| 5 | 0.406 | -5.28881E-02 | 1.30847E-02 | -3.56975E-03 | 1.99139E-05 | 0 |
| 6 | 0 | -1.41153E-02 | -1.95999E-03 | 2.72113E-03 | -1.15667E-04 | 0 |
| 7 | -9.887 | -1.49605E-02 | 5.1768E-03 | -5.42208E-03 | 1.15567E-03 | 0 |
| 8 | 1.465 | -6.20596E-03 | 2.29361E-02 | -6.34203E-03 | 7.2384E-04 | 2.78089E-05 |
| 9 | -1.484 | 1.80961E-02 | -7.68615E-03 | 2.67933E-03 | -9.23774E-05 | -4.41666E-05 |
| 10 | 8.171 | 6.89743E-03 | -5.88765E-03 | 4.91031E-04 | 2.30872E-05 | -2.58392E-06 |
| 11 | -7.117 | -1.39411E-02 | 1.997E-03 | -3.92145E-04 | 2.8602E-05 | -6.82907E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
