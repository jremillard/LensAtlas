# Miniature camera lens, 4 elements, 3.57 mm, f/2.15

- lens: US9316809B2/embodiment-4
- source: US9316809B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.15
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
imaging device and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal length is
3.57 mm at f/2.15, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.187 | air | stop |
| 2 | 1.705 | 0.987 | 1.544 / 55.9 | element 1, asphere |
| 3 | -77.224 | 0.294 | air | asphere |
| 4 | -1.86 | 0.342 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.633 | 0.207 | air | asphere |
| 6 | -2.277 | 0.462 | 1.65 / 21.4 | element 3, asphere |
| 7 | 8.608 | 0.136 | air | asphere |
| 8 | 1.278 | 1.152 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.69 | 0.6 | air | asphere |
| 10 | infinity | 0.175 | 1.517 / 64.2 |  |
| 11 | infinity | 0.244 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5284 | 1.5555E-02 | 9.775E-02 | -6.3546E-01 | 2.0154E+00 | -3.6192E+00 | 3.3717E+00 | -1.2859E+00 |
| 3 | -82.321 | -7.679E-02 | -1.8037E-01 | 4.2528E-01 | -1.0276E+00 | 1.5471E+00 | -1.2251E+00 | 3.9146E-01 |
| 4 | -10.023 | -9.4993E-02 | -3.2447E-01 | 9.4593E-01 | -1.1306E+00 | 9.905E-01 | -6.7804E-01 | 2.3177E-01 |
| 5 | -20.154 | 9.6516E-02 | -1.8855E-01 | -1.1584E-02 | 8.4592E-01 | -1.1696E+00 | 6.5693E-01 | -1.3372E-01 |
| 6 | -53.05 | 4.4672E-01 | -1.0158E+00 | 1.3693E+00 | -1.1979E+00 | 6.0287E-01 | -1.4062E-01 | 5.3058E-03 |
| 7 | -19.32 | -1.7514E-02 | -2.1604E-02 | 3.7506E-02 | -4.1191E-02 | 2.3609E-02 | -6.5424E-03 | 6.8712E-04 |
| 8 | -7.7346 | -1.3867E-01 | 8.2564E-02 | -6.5904E-02 | 3.6469E-02 | -1.0566E-02 | 1.5115E-03 | -8.5167E-05 |
| 9 | -4.8589 | -6.0893E-02 | 2.1397E-02 | -6.8009E-03 | 9.2734E-04 | 4.8994E-05 | -2.707E-05 | 2.0278E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.94 | mm | 0.104 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.73 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.85 | mm | 0.0388 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
