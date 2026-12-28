# Miniature camera lens, 6 elements, 3.736 mm, f/2.1

- lens: US11353684B2/embodiment-3
- source: US11353684B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.736
- f_number: 2.1
- half_field_deg: 38.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.736 mm at f/2.1, with a half field of
38.53 degrees.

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
- Half field: 38.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air | stop in the patent, stop |
| 2 | 3.8837 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.3493 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.8204 | 0.7 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -7.6162 | 0.285 | air | 4 in the patent, asphere |
| 6 | 3.2539 | 0.245 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.7093 | 0.538 | air | 6 in the patent, asphere |
| 8 | -2.3903 | 0.896 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.396 | 0.03 | air | 8 in the patent, asphere |
| 10 | 6.476 | 0.634 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -5.6612 | 0.48 | air | 10 in the patent, asphere |
| 12 | -1.9594 | 0.255 | 1.883 / 40.77 | 11 in the patent, element 6, asphere |
| 13 | 5.4389 | 0.08 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -24.007 | -9.7229E-02 | 4.7065E-02 | -9.082E-02 | -1.8226E-02 | 2.6077E-01 | -3.3977E-01 | 1.453E-01 |
| 3 | -40.012 | -5.1409E-02 | 6.2098E-02 | -2.3925E-01 | 3.9334E-01 | -3.475E-01 | 1.1916E-01 | 4.1485E-03 |
| 4 | -21.222 | 1.1543E-01 | 4.635E-02 | -1.3648E-01 | 1.4802E-01 | -7.0228E-02 | -9.3861E-04 | 8.3797E-03 |
| 5 | 18.844 | -7.4829E-02 | 6.5584E-02 | 5.7895E-02 | -1.9409E-01 | 3.0976E-01 | -2.5256E-01 | 7.4787E-02 |
| 6 | 0.33111 | -2.5399E-01 | -5.0766E-04 | 7.4839E-02 | -1.8741E-02 | -2.9076E-02 | 2.5796E-02 | -1.3586E-02 |
| 7 | -6.0954 | -1.4492E-01 | -1.1408E-02 | 3.5576E-02 | 7.9175E-03 | -8.5107E-03 | -1.0262E-02 | 7.7892E-03 |
| 8 | 2.5002 | 1.4155E-02 | -3.0816E-02 | 1.9079E-03 | -1.9419E-02 | -6.7632E-03 | 8.3724E-03 | 6.6601E-03 |
| 9 | -2.4832 | -8.716E-02 | 1.4609E-02 | -7.6971E-03 | -5.1836E-05 | -1.0511E-03 | -2.8592E-05 | 4.5588E-04 |
| 10 | 11.845 | -4.9638E-02 | 1.3629E-03 | -2.2011E-03 | -2.2258E-04 | 2.7859E-04 | 7.3994E-05 | -3.8877E-05 |
| 11 | 6.3254 | 8.9323E-03 | -1.5997E-02 | 1.2261E-03 | 2.2396E-04 | 1.2588E-06 | -4.3116E-06 | 4.6685E-06 |
| 12 | -6.2449 | -4.7995E-02 | 1.9862E-03 | 4.8478E-04 | -2.2348E-04 | -3.0331E-05 | 1.9351E-06 | 4.4082E-06 |
| 13 | 3.1739 | -5.4785E-02 | 1.0727E-02 | -1.6178E-03 | 4.5346E-05 | 8.1035E-06 | 2.9151E-07 | -1.2368E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.736 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.53 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
