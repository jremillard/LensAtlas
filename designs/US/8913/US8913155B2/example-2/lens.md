# Miniature camera lens, 5 elements, 4.9 mm

- lens: US8913155B2/example-2
- source: US8913155B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image forming optical system, image
pickup apparatus using the same, and information processing apparatus". It has 5 elements and 10
aspheric surfaces. The focal length is 4.9 mm.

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
- Field: image heights up to 4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.21 | air | stop |
| 2 | 2.459 | 0.55 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -21.614 | 0.16 | air | asphere |
| 4 | 7.699 | 0.33 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.078 | 0.27 | air | asphere |
| 6 | 3.677 | 0.45 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 14.105 | 0.76 | air | asphere |
| 8 | -2.745 | 0.74 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -1.171 | 0.48 | air | asphere |
| 10 | 4.656 | 0.4 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.204 | 0.75 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.044 | 2.4931E-03 | 1.72515E-03 | -3.13537E-03 | 0 | 0 |
| 3 | -3.793 | -1.49471E-02 | 5.54994E-02 | -5.83938E-02 | 1.92555E-02 | 0 |
| 4 | -152.889 | -5.55246E-02 | 1.35201E-01 | -1.23385E-01 | 3.9567E-02 | 0 |
| 5 | -10.082 | -5.81291E-03 | 7.85361E-02 | -6.52767E-02 | 1.71395E-02 | 0 |
| 6 | -33.196 | 2.02435E-02 | -3.57377E-02 | 2.70758E-02 | -5.41416E-03 | 0 |
| 7 | -417.653 | 1.01548E-03 | -7.17533E-03 | -8.13242E-03 | 5.39293E-03 | 0 |
| 8 | 0.009 | -4.05578E-03 | 1.33966E-02 | -4.8023E-03 | -1.86127E-04 | -9.88582E-05 |
| 9 | -2.381 | -1.27976E-02 | -6.20545E-03 | 7.77262E-03 | -1.28568E-03 | -1.02634E-05 |
| 10 | -169.578 | -2.39409E-02 | 2.87488E-03 | 5.87744E-05 | -2.50853E-05 | 1.03377E-06 |
| 11 | -6.968 | -2.91346E-02 | 5.01845E-03 | -6.85431E-04 | 5.11495E-05 | -1.52851E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the patent prints this height with the tables.
- Aperture: the plots of the patent are labelled with this F-number.
