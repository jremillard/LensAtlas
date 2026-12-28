# Miniature camera lens, 7 elements, 5.19 mm, f/2.2

- lens: USRE46711E/embodiment-9
- source: USRE46711E
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 2.2
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.19 mm at f/2.2, with a
half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.01666 | 0.778 | 1.53 / 55.8 | element 1, asphere |
| 2 | 15.1316 | 0.073 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 6.8707 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.4365 | 0.396 | air | asphere |
| 6 | -11.2874 | 0.443 | 1.53 / 55.8 | element 3, asphere |
| 7 | -5.3092 | 0.131 | air | asphere |
| 8 | -75.949 | 0.275 | 1.614 / 25.6 | element 4, asphere |
| 9 | 23.276 | 0.512 | air | asphere |
| 10 | -1.50746 | 0.306 | 1.583 / 30.2 | element 5, asphere |
| 11 | -1.77093 | 0.09 | air | asphere |
| 12 | 5.383 | 0.64 | 1.53 / 55.8 | element 6, asphere |
| 13 | -3.6381 | 0.58 | air | asphere |
| 14 | -5.5259 | 0.46 | 1.514 / 56.8 | element 7, asphere |
| 15 | 2.70466 | 0.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.706581 | -5.20571E-03 | -1.43494E-02 | 2.44478E-02 | -2.85733E-02 | 1.5365E-02 | -3.67572E-03 |
| 2 | 1.43308 | -4.45093E-02 | 5.06872E-02 | -2.98149E-02 | 4.01557E-03 | 2.22862E-03 | -7.58506E-04 |
| 4 | -17.0988 | -9.8387E-02 | 1.09598E-01 | -5.98233E-02 | 7.18376E-03 | 1.169E-02 | -4.15965E-03 |
| 5 | -6.76507 | -5.123E-02 | 6.89375E-02 | -3.70644E-02 | 1.10013E-02 | 6.9525E-04 | 1.09866E-03 |
| 6 | -50 | -2.97615E-02 | -1.00827E-02 | -4.95992E-04 | -1.06053E-02 | 5.81239E-03 | -1.3734E-08 |
| 7 | -3.60203 | -5.9824E-02 | 1.66271E-02 | -1.72316E-02 | 1.09129E-03 | 2.17693E-03 | -2.13849E-04 |
| 8 | 3 | -1.3976E-01 | -5.04354E-03 | 7.79298E-03 | 1.30186E-03 | -2.58667E-04 | 3.54222E-04 |
| 9 | 0.600756 | -7.64183E-02 | -2.27892E-02 | 1.09834E-02 | 8.03602E-04 | -4.5979E-04 | 1.04242E-04 |
| 10 | -1.33044 | 1.60132E-01 | -1.65334E-01 | 8.79958E-02 | -4.25563E-02 | 1.38851E-02 | -1.79214E-03 |
| 11 | -1.94664 | 1.88715E-02 | -4.82161E-02 | 2.72834E-02 | -1.16685E-02 | 2.87178E-03 | -1.95884E-04 |
| 12 | -31.6527 | -7.21293E-02 | 2.94689E-02 | -7.19999E-03 | 8.26684E-04 | -1.98203E-04 | 2.72684E-05 |
| 13 | -13.2837 | -7.6992E-03 | -8.05827E-03 | 9.5559E-03 | -3.64828E-03 | 5.79269E-04 | -3.34003E-05 |
| 14 | -20 | -4.22026E-02 | 7.35719E-03 | -2.91687E-04 | -1.57467E-05 | 8.72367E-07 | 1.39566E-08 |
| 15 | -10.2392 | -2.47789E-02 | 3.72634E-03 | -5.55536E-04 | 5.20424E-05 | -3.10945E-06 | 9.28903E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.0208 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.88 | mm | 0.087 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.44 | mm | 0.148 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.98 | mm | 0.232 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -30.36 | mm | 0.243 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.2 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
