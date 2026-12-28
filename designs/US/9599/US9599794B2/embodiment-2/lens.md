# Wide-angle lens, 5 elements, 3.045 mm, f/1.4

- lens: US9599794B2/embodiment-2
- source: US9599794B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.045
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.045 mm at
f/1.4, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.5199 | 0.633953 | 1.65 / 21.4 | element 1, asphere |
| 2 | -3.29534 | 0.539549 | air | asphere |
| 3 | infinity | -0.26732 | air | stop |
| 4 | 5.32819 | 0.256081 | 1.514 / 56.8 | element 2, asphere |
| 5 | 2.90562 | 0.214751 | air | asphere |
| 6 | 5.76049 | 2.25 | 1.565 / 58 | element 3, asphere |
| 7 | -1.23591 | 0.068369 | air | asphere |
| 8 | -1.22369 | 0.44095 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.42488 | 0.43528 | air | asphere |
| 10 | 20.15529 | 0.531272 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.74207 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.369886 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -32.111489 | 1.70448E-02 | 8.58212E-03 | -4.73154E-03 | 1.82736E-03 | -4.01244E-04 | 4.4698E-05 |
| 2 | -29.043197 | 5.44336E-02 | -1.58941E-02 | 8.98647E-03 | 2.30323E-03 | -3.78821E-03 | 1.21091E-03 |
| 4 | 20.538497 | 2.3669E-01 | -2.84178E-01 | 1.97091E-01 | -3.05007E-02 | -4.55037E-02 | 2.24753E-02 |
| 5 | 2.893875 | 1.25318E-01 | -2.75917E-01 | 2.44372E-01 | -5.88377E-02 | -6.05169E-02 | 3.46406E-02 |
| 6 | 7.796234 | -1.94309E-02 | 3.54828E-02 | -9.14755E-02 | -1.3404E-02 | 1.12767E-01 | -6.98898E-02 |
| 7 | 0 | 9.12064E-02 | -3.25066E-02 | 1.21732E-02 | -7.31762E-04 | -1.42096E-03 | 4.50126E-04 |
| 8 | -0.529239 | 2.85489E-02 | 2.77193E-02 | -7.88676E-04 | -7.3992E-04 | 2.04814E-04 | 7.889E-05 |
| 9 | -0.595565 | 2.23253E-02 | 5.27678E-03 | 5.95196E-03 | -1.24426E-03 | 1.84562E-04 | -3.09911E-05 |
| 10 | -50 | -8.9245E-02 | 2.7823E-02 | -8.37179E-03 | -4.1736E-05 | 6.66916E-04 | -1.11326E-04 |
| 11 | -5.806512 | -2.98001E-02 | 5.5057E-03 | -8.32298E-04 | 4.58552E-05 | 2.88566E-06 | -3.94115E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04499 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.83352 | mm | 0.0547 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.8556 | mm | 0.103 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.03175 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -100.002 | mm | 0.8 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.28643 | mm | 0.0263 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element1` (calculated 6.89179): computed at the 555 nm reference wavelength
  while the 1.65/21.4 index looks like a d-line value (about 0.9%).
- **Doubtful value** `f_element4` (calculated -97.6071): nearly powerless meniscus, so the focal
  length is very sensitive to rounding/index; calc differs by a few percent.
- **Doubtful value** `ih` (calculated 1.4661): the printed height may be that of the image sensor,
  or a rounded field angle.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
