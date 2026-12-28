# Infrared lens, 6 elements, 1.38 mm, f/1.25

- lens: US10509202B2/embodiment-4
- source: US10509202B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 1.25
- half_field_deg: 70
- wavelength_um: 0.865
- reading: program

## Description

An infrared lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 1.38 mm at f/1.25, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.865 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.276 | 0.8 | 1.716 / 54.8 | element 1 |
| 2 | 3.305 | 0.286 | air |  |
| 3 | 1.148 | 0.733 | 1.538 / 56 | element 2, asphere |
| 4 | 0.714 | 1.988 | air | asphere |
| 5 | 12.442 | 0.403 | 1.641 / 20.4 | element 3, asphere |
| 6 | -12.626 | 1.016 | air | asphere |
| 7 | -2.63 | 1.473 | 1.538 / 56 | element 4, asphere |
| 8 | -2.664 | 0.658 | air | asphere |
| 9 | infinity | -0.199 | air | stop |
| 10 | 3.785 | 0.989 | 1.538 / 56 | element 5, asphere |
| 11 | -3.658 | 2.043 | air | asphere |
| 12 | 2.175 | 0.672 | 1.538 / 55.3 | element 6, asphere |
| 13 | 3.736 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.437 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -2.1642 | 7.7162E-02 | -4.9393E-02 | 1.3056E-02 | -1.8239E-03 | 1.3563E-04 | -4.2791E-06 |
| 4 | -1.3123 | 6.7716E-02 | -6.9346E-02 | 2.387E-02 | -3.9456E-03 | 2.8336E-04 | -5.7545E-06 |
| 5 | 19.957 | 2.3556E-02 | 1.4483E-02 | -1.358E-02 | 4.581E-03 | -7.1314E-04 | 4.0169E-05 |
| 6 | -90 | 2.9007E-02 | 1.5527E-02 | -1.3729E-02 | 4.89E-03 | -6.1502E-04 | 3.5756E-06 |
| 7 | -0.098957 | 5.3469E-03 | -1.1028E-02 | 8.0427E-03 | -3.4639E-03 | 9.1633E-04 | -9.4327E-05 |
| 8 | -1.7812 | -7.3527E-03 | 1.3629E-03 | 7.9789E-04 | -1.811E-04 | -1.7417E-05 | 2.6177E-05 |
| 10 | -0.47688 | -1.1218E-02 | 2.2535E-03 | -1.4942E-03 | 4.7584E-04 | -7.7404E-05 | 0 |
| 11 | -3.1846 | -1.6292E-02 | 2.4631E-03 | -1.3172E-03 | 4.6925E-04 | -8.514E-05 | 0 |
| 12 | -1.6066 | -2.3087E-02 | 1.4348E-02 | -1.3169E-02 | 3.2006E-03 | -6.9579E-04 | 9.3602E-05 |
| 13 | 2.2528 | -6.8319E-02 | 5.6377E-02 | -4.762E-02 | 1.6642E-02 | -2.7903E-03 | 1.7577E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.36 | mm | 0.0509 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.6 | mm | 0.0688 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.84 | mm | 0.0787 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.08 | mm | 0.217 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.41 | mm | 0.0673 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
