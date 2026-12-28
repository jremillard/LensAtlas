# Miniature camera lens, 6 elements, 4.182 mm, f/1.85

- lens: US12130411B2/embodiment-3
- source: US12130411B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.182
- f_number: 1.85
- half_field_deg: 41.47
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.182 mm at f/1.85, with a half
field of 41.47 degrees.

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
- Half field: 41.465 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.343 | air | stop in the patent, stop |
| 2 | 1.753 | 0.707 | 1.5357 / 74.64 | 1 in the patent, element 1, asphere |
| 3 | 4.645 | 0.145 | air | 2 in the patent, asphere |
| 4 | 7.442 | 0.209 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.243 | 0.296 | air | 4 in the patent, asphere |
| 6 | -59.1 | 0.434 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -86.897 | 0.133 | air | 6 in the patent, asphere |
| 8 | 3.589 | 0.226 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 3.106 | 0.37 | air | 8 in the patent, asphere |
| 10 | 6.053 | 0.819 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -2.065 | 0.472 | air | 10 in the patent, asphere |
| 12 | -3.559 | 0.461 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 2.048 | 0.469 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.317 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20349 | 8.1332E-03 | 5.8542E-03 | -2.4572E-02 | 8.152E-02 | -1.43E-01 | 1.48E-01 | -8.9734E-02 |
| 3 | 8.9833 | -6.4829E-02 | 6.9381E-02 | -1.3464E-01 | 8.8492E-03 | 4.3487E-01 | -8.1176E-01 | 6.9464E-01 |
| 4 | -18.985 | -9.3331E-02 | 4.3861E-02 | 1.0555E-01 | -4.1339E-01 | 9.3534E-01 | -1.1916E+00 | 8.5474E-01 |
| 5 | 20.753 | -8.039E-02 | 1.1165E-02 | 2.3721E-01 | -1.1162E+00 | 3.4342E+00 | -6.4392E+00 | 7.0787E+00 |
| 6 | 2793 | -6.7414E-02 | 1.2354E-01 | -8.1848E-01 | 2.1816E+00 | -3.1049E+00 | 1.6609E+00 | 1.0014E+00 |
| 7 | 3140.9 | -1.8112E-01 | 2.6067E-01 | -5.1535E-01 | 6.0163E-01 | -3.2327E-01 | -2.5271E-01 | 5.582E-01 |
| 8 | -69.014 | -2.8258E-01 | 1.5999E-01 | 1.7127E-01 | -8.5374E-01 | 1.4382E+00 | -1.3356E+00 | 7.3115E-01 |
| 9 | -49.615 | -1.8365E-01 | -1.2802E-02 | 2.5221E-01 | -4.4075E-01 | 4.2614E-01 | -2.3602E-01 | 7.4238E-02 |
| 10 | -57.122 | 1.341E-02 | -5.0185E-02 | 6.6289E-02 | -6.1844E-02 | 3.5986E-02 | -1.3122E-02 | 2.8217E-03 |
| 11 | -1.1673 | 8.029E-02 | -6.3126E-02 | 7.2285E-02 | -5.1567E-02 | 2.2604E-02 | -6.4549E-03 | 1.1708E-03 |
| 12 | -0.25299 | -1.4527E-01 | 7.9207E-02 | -2.3776E-02 | 5.1734E-03 | -8.1142E-04 | 8.7499E-05 | -6.1502E-06 |
| 13 | -10.931 | -9.0926E-02 | 5.357E-02 | -2.489E-02 | 8.1654E-03 | -1.8154E-03 | 2.6078E-04 | -2.2867E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.9329E-02 | -4.0112E-03 |
| 3 | -2.9396E-01 | 4.8682E-02 |
| 4 | -3.1891E-01 | 4.7249E-02 |
| 5 | -4.2104E+00 | 1.0487E+00 |
| 6 | -1.7105E+00 | 6.2373E-01 |
| 7 | -3.5751E-01 | 8.2119E-02 |
| 8 | -2.2219E-01 | 2.8793E-02 |
| 9 | -1.2393E-02 | 8.5538E-04 |
| 10 | -3.2549E-04 | 1.5958E-05 |
| 11 | -1.2199E-04 | 5.5374E-06 |
| 12 | 2.5693E-07 | -4.5007E-09 |
| 13 | 1.1065E-06 | -2.2551E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.182 | mm | 0.0167 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.828 | mm | 0.0386 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -27.22 | mm | 0.218 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -339.803 | mm | 2.72 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -45.332 | mm | 0.363 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.921 | mm | 0.0234 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.311 | mm | 0.0185 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.465 deg | 3.905 | mm | 0.0781 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
- The sixth lens has free-form surfaces (Table 9). They are nearly rotationally symmetric and are
  shown with their x-z section (the X^n Y^0 terms). The printed IH 7.810 mm is the full diagonal.
- **Doubtful value** `f_element2` (calculated -27.533): printed -27.22 against -27.533 from the
  table; consistent with element focal lengths computed at a green wavelength (about 550 nm) rather
  than with the printed d-line indices.
