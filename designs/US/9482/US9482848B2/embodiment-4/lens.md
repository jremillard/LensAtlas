# Miniature camera lens, 5 elements, 3.669 mm, f/1.8

- lens: US9482848B2/embodiment-4
- source: US9482848B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.669
- f_number: 1.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.669 mm at
f/1.8, with a half field of 38 degrees.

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
- Half field: 38.0002 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.392204 | air | stop |
| 2 | 1.47246 | 0.56823 | 1.565 / 58 | element 1, asphere |
| 3 | 4.22322 | 0.2571 | air | asphere |
| 4 | -2.17607 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -3.74148 | 0.05 | air | asphere |
| 6 | 1.74843 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.17049 | 0.42271 | air | asphere |
| 8 | -2.96336 | 0.734666 | 1.565 / 58 | element 4, asphere |
| 9 | -1.07904 | 0.34827 | air | asphere |
| 10 | -2.69019 | 0.30993 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.86593 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.659092 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.144178 | -3.09417E-03 | 2.90501E-02 | -6.50462E-02 | 4.94657E-02 | -1.40567E-03 | -2.5502E-02 |
| 3 | -4.741471 | -1.03313E-02 | -5.76975E-02 | 2.6574E-02 | -2.74563E-02 | -1.3765E-02 | 1.54939E-02 |
| 4 | -24.808439 | 1.88515E-02 | 1.11508E-02 | 5.11714E-02 | -2.90948E-02 | -3.50726E-02 | 4.52172E-02 |
| 5 | 4.480905 | 1.08214E-01 | 3.34387E-02 | -2.20838E-02 | 4.2087E-02 | 3.3916E-03 | -5.62364E-02 |
| 6 | -11.48824 | -1.36116E-01 | -1.08349E-01 | -7.06977E-02 | -3.83029E-02 | 1.33994E-01 | -5.05373E-02 |
| 7 | -1.768303 | -1.37853E-01 | -1.43947E-01 | 1.17547E-01 | -9.06723E-03 | -5.38319E-02 | 7.57387E-02 |
| 8 | 1.452197 | -7.42195E-02 | 4.2057E-02 | 2.13734E-02 | 1.84734E-01 | -2.64744E-01 | 9.65401E-02 |
| 9 | -2.35283 | -8.8353E-02 | 1.20653E-02 | -4.02883E-03 | 1.28522E-03 | -2.70673E-05 | 3.21213E-05 |
| 10 | -50 | -2.65408E-02 | 6.71431E-03 | -6.17951E-03 | 2.07124E-03 | -2.83773E-04 | 1.16294E-05 |
| 11 | -5.052214 | -2.53007E-02 | 3.76908E-03 | -5.44226E-04 | 1.60264E-05 | 3.90835E-06 | -3.23128E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66926 | mm | 0.0147 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.71127 | mm | 0.0297 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.3579 | mm | 0.0669 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.551 | mm | 0.0924 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.62392 | mm | 0.021 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.56007 | mm | 0.0205 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.0002 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -8.42563): printed focal lengths are at the 555 nm
  reference wavelength, indices are d-line (-8.358 vs -8.426).
- **Doubtful value** `f_element3` (calculated 11.657): printed focal lengths are at the 555 nm
  reference wavelength, indices are d-line (11.551 vs 11.657).
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
