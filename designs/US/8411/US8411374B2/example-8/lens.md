# Miniature camera lens, 5 elements, 4.35 mm

- lens: US8411374B2/example-8
- source: US8411374B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.35 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.37 | air | stop |
| 2 | 1.852 | 0.72 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -6.069 | 0.05 | air | asphere |
| 4 | 5.442 | 0.33 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 1.496 | 0.56 | air | asphere |
| 6 | 9.7 | 0.49 | 1.53463 / 56.22 | element 3, asphere |
| 7 | -6.901 | 0.24 | air | asphere |
| 8 | -1.544 | 0.56 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -0.91 | 0.19 | air | asphere |
| 10 | 10.666 | 0.44 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.253 | 0.5 | air | asphere |
| 12 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.676 | 1.61049E-02 | 2.26171E-03 | 5.41444E-03 | 0 | 0 |
| 3 | -185.53 | 1.15829E-02 | 3.11626E-02 | -2.18882E-02 | 0 | 0 |
| 4 | -31.283 | -3.28836E-02 | 7.18491E-02 | -5.98942E-02 | 5.19789E-03 | 0 |
| 5 | -0.716 | -1.41727E-01 | 1.76225E-01 | -1.18361E-01 | 3.12245E-02 | 0 |
| 6 | -88.287 | -4.64226E-02 | -2.55239E-02 | 1.32528E-02 | 2.60246E-03 | 0 |
| 7 | -0.369 | -9.20295E-02 | 5.56217E-02 | -4.51346E-02 | 1.82754E-02 | 0 |
| 8 | -0.092 | 1.22811E-02 | 1.08701E-01 | -4.29172E-02 | 1.3603E-02 | -1.99685E-03 |
| 9 | -2.616 | -2.02901E-02 | -3.83308E-03 | 2.42E-02 | -4.01659E-03 | -5.3441E-04 |
| 10 | 0 | -8.54285E-02 | -7.10526E-03 | 3.52045E-03 | 1.31509E-03 | -2.84334E-04 |
| 11 | -8.928 | -7.72434E-02 | 1.61168E-02 | -3.79642E-03 | 6.16874E-04 | -5.37424E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
