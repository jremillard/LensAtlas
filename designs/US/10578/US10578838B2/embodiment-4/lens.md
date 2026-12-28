# Miniature camera lens, 5 elements, 5.14 mm, f/2.69

- lens: US10578838B2/embodiment-4
- source: US10578838B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 2.69
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.14 mm at f/2.69, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.435 | air | stop |
| 2 | 1.295 | 0.607 | 1.545 / 56 | element 1, asphere |
| 3 | 11.816 | 0.136 | air | asphere |
| 4 | -5.723 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 5 | 5.321 | 0.251 | air | asphere |
| 6 | infinity | 0.11 | air |  |
| 7 | 6.491 | 0.343 | 1.66 / 20.4 | element 3, asphere |
| 8 | 22.196 | 0.333 | air | asphere |
| 9 | -4.684 | 0.31 | 1.566 / 37.4 | element 4, asphere |
| 10 | -4.955 | 1.096 | air | asphere |
| 11 | -2.976 | 0.518 | 1.544 / 56 | element 5, asphere |
| 12 | 14.994 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19022 | 3.9531E-04 | 7.3354E-02 | -1.1992E-01 | 1.0867E-01 | -8.3562E-03 | 0 | 0 |
| 3 | 76.822 | -2.23E-02 | 3.5885E-01 | -1.072E+00 | 1.7351E+00 | -1.0132E+00 | 0 | 0 |
| 4 | 2.0354 | 9.1446E-02 | 4.1634E-01 | -1.5031E+00 | 2.9466E+00 | -2.6351E+00 | 6.8296E-01 | 0 |
| 5 | 20.084 | 5.2396E-02 | 6.6695E-01 | -2.4937E+00 | 6.0551E+00 | -6.8991E+00 | 2.9004E+00 | 0 |
| 7 | 15.255 | -2.3014E-01 | 2.1123E-01 | -3.9334E-01 | 1.0753E+00 | -8.3422E-01 | 1.4862E-01 | 0 |
| 8 | 90 | -2.5874E-01 | 5.3563E-02 | 2.1119E-01 | -4.1111E-01 | 7.2733E-01 | -3.8318E-01 | 0 |
| 9 | -16.436 | -1.5142E-01 | -3.3488E-02 | -4.5703E-02 | 3.3097E-01 | -3.7264E-01 | 2.0376E-01 | -7.2624E-02 |
| 10 | -17.189 | 3.4366E-04 | 4.8047E-03 | 4.5503E-02 | -3.0512E-02 | -1.0154E-02 | 1.12E-02 | -2.2002E-03 |
| 11 | -19.759 | -1.9117E-01 | 1.7372E-01 | -9.9325E-02 | 3.6074E-02 | -7.7153E-03 | 8.8412E-04 | -4.185E-05 |
| 12 | 25.672 | -1.3683E-01 | 8.7379E-02 | -4.1123E-02 | 1.2336E-02 | -2.3345E-03 | 2.5005E-04 | -1.1151E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.78 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -257.49 | mm | 2.06 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
