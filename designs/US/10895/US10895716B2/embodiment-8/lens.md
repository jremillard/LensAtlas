# Infrared lens, 6 elements, 2.2 mm, f/2.24

- lens: US10895716B2/embodiment-8
- source: US10895716B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2.24
- half_field_deg: 58.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 12 aspheric surfaces. The focal length is 2.2 mm at f/2.24, with a half field of 58.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.284 | 1.534 / 62.9 | element 1, asphere |
| 2 | 3.506 | 0.858 | air | asphere |
| 3 | infinity | -0.004 | air | stop |
| 4 | 4.241 | 0.735 | 1.567 / 28.2 | element 2, asphere |
| 5 | -1.304 | -0.117 | air | asphere |
| 6 | infinity | 0.146 | air |  |
| 7 | 2.63 | 0.2 | 1.641 / 19.4 | element 3, asphere |
| 8 | 1.503 | 0.541 | air | asphere |
| 9 | -2.303 | 0.663 | 1.641 / 19.4 | element 4, asphere |
| 10 | -0.722 | 0.02 | air | asphere |
| 11 | -44.05 | 0.266 | 1.641 / 19.4 | element 5, asphere |
| 12 | -5.877 | 0.031 | air | asphere |
| 13 | -2.879 | 0.351 | 1.641 / 19.4 | element 6, asphere |
| 14 | 1.119 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.508 / 64.2 |  |
| 16 | infinity | 0.428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -99 | 3.3193E-01 | -2.9839E-01 | 3.7308E-01 | -3.7853E-01 | 2.7908E-01 | -1.2245E-01 | 2.1609E-02 |
| 2 | -6.436 | 5.2318E-01 | -5.4869E-01 | 1.8824E+00 | -3.8855E+00 | 4.7978E+00 | -2.3367E+00 | 0 |
| 4 | -99 | 1.0502E-01 | -7.7063E-01 | 1.6655E+00 | -3.1505E+00 | 0 | 0 | 0 |
| 5 | -0.53717 | -3.0628E-01 | 1.0136E+00 | -3.1507E+00 | 4.3929E+00 | -2.8488E+00 | 0 | 0 |
| 7 | -59.836 | -2.0307E-01 | 2.214E-01 | -5.7701E-01 | 6.9399E-01 | -4.4695E-01 | 1.8573E-01 | 0 |
| 8 | -2.2343 | -2.9278E-01 | 3.8684E-01 | -4.0163E-01 | 2.3412E-01 | -5.1551E-02 | 0 | 0 |
| 9 | -15.706 | -2.2973E-02 | 1.6467E-01 | -4.481E-01 | 7.7032E-01 | -6.8728E-01 | 3.0761E-01 | -5.581E-02 |
| 10 | -1.2748 | 5.5475E-01 | -8.4599E-01 | 8.1546E-01 | -6.1104E-01 | 3.831E-01 | -1.4072E-01 | 2.0141E-02 |
| 11 | -99 | -4.2502E-01 | 1.3042E+00 | -1.9648E+00 | 1.4258E+00 | -5.5022E-01 | 1.1063E-01 | -9.1527E-03 |
| 12 | 3.9005 | -5.0145E-01 | 1.9027E+00 | -2.9787E+00 | 2.5432E+00 | -1.3061E+00 | 4.161E-01 | -8.0709E-02 |
| 13 | -43.68 | 2.0801E-01 | -4.3435E-01 | 3.8704E-01 | -1.8608E-01 | 5.2359E-02 | -8.683E-03 | 7.9096E-04 |
| 14 | -1.06 | -4.2118E-01 | 2.8976E-01 | -1.6398E-01 | 7.5402E-02 | -2.6744E-02 | 6.696E-03 | -1.0796E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 8.7416E-03 | -4.0548E-04 |
| 13 | -3.0681E-05 | 0 |
| 14 | 9.8992E-05 | -3.8862E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.81 | mm | 0.0545 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.85 | mm | 0.0148 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.41 | mm | 0.0113 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.55 | mm | 0.0844 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.21 | mm | 0.00968 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
