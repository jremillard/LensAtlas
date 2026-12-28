# Miniature camera lens, 6 elements, 3.938 mm, f/2.03

- lens: US11209622B2/embodiment-2
- source: US11209622B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.938
- f_number: 2.03
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.938 mm at f/2.03, with a half field
of 39.35 degrees.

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
- Half field: 39.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 2.146 | 0.22 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.444 | 0.03 | air | 2 in the patent, asphere |
| 4 | 3.359 | 0.659 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.425 | 0.178 | air | 4 in the patent, asphere |
| 6 | 91.209 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.069 | 0.376 | air | 6 in the patent, asphere |
| 8 | 3.611 | 0.446 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 4.651 | 0.405 | air | 8 in the patent, asphere |
| 10 | -31.022 | 0.569 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.303 | 0.387 | air | 10 in the patent, asphere |
| 12 | -4.223 | 0.39 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.613 | 0.793 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.6803 | -2.6951E-02 | -3.7422E-02 | -4.0623E-04 | -1.2184E-02 | -6.3043E-03 | 2.9663E-02 | -1.3342E-02 |
| 3 | -3.6353 | -3.2509E-02 | -1.2893E-02 | -6.9526E-03 | -2.046E-03 | 5.8074E-03 | 4.3216E-03 | -3.8028E-03 |
| 4 | 0.95557 | -3.7225E-03 | 2.7356E-02 | -1.3393E-03 | -3.7774E-05 | -5.1447E-03 | -3.1423E-03 | 2.2642E-03 |
| 5 | -0.48546 | 3.727E-03 | -3.0227E-02 | 9.6775E-03 | 3.2659E-03 | -6.5895E-04 | -1.3184E-03 | 3.009E-04 |
| 6 | 0 | -4.2799E-02 | -3.9504E-03 | 1.0162E-02 | 6.6486E-03 | 1.4313E-03 | -5.6444E-04 | -3.2063E-04 |
| 7 | -11.429 | -8.8635E-03 | 6.1782E-03 | 1.1901E-02 | -6.2969E-04 | -1.0922E-03 | 5.5975E-04 | 1.1134E-03 |
| 8 | 0 | -4.8301E-02 | 1.125E-02 | 4.286E-04 | -6.0535E-04 | -2.4172E-04 | -6.1824E-05 | 8.1242E-07 |
| 9 | 0 | -5.0749E-02 | 8.3723E-04 | 1.2495E-03 | 2.3337E-04 | -1.239E-04 | -4.3314E-05 | -4.991E-06 |
| 10 | 0 | -3.2543E-02 | -4.4161E-03 | -1.3761E-03 | -7.0387E-04 | -7.8099E-05 | 3.2553E-05 | 4.2053E-05 |
| 11 | -3.9688 | -2.381E-02 | 1.0084E-02 | 9.7332E-04 | -1.0045E-04 | -2.7217E-05 | -6.0503E-06 | 1.61E-07 |
| 12 | 0 | -1.6721E-02 | 2.6269E-03 | 2.2638E-04 | 2.0314E-05 | -7.333E-07 | -4.5461E-07 | -7.423E-08 |
| 13 | -9.6693 | -2.6453E-02 | 2.9408E-03 | -3.187E-04 | -6.4854E-06 | 9.7667E-07 | 1.2538E-07 | -4.4079E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.938 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.355 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
