# Miniature camera lens, 8 elements, 9 mm, f/1.91

- lens: US11886042B2/embodiment-2
- source: US11886042B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 1.91
- half_field_deg: 23.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The patent prints no focal length; the table
gives 9.076 mm at f/1.91.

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
- Half field: 23.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.033 | air | stop |
| 2 | 3.125 | 1.231 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 5.22 | 0.076 | air | 2 in the patent, asphere |
| 4 | 2.548 | 0.3 | 1.68 / 18.4 | 3 in the patent, element 2, asphere |
| 5 | 2.803 | 0.303 | air | 4 in the patent, asphere |
| 6 | 10.251 | 1.011 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -22.869 | 0.1 | air | 6 in the patent, asphere |
| 8 | 10.191 | 0.323 | 1.68 / 18.4 | 7 in the patent, element 4, asphere |
| 9 | 4.496 | 0.64 | air | 8 in the patent, asphere |
| 10 | 13.274 | 0.403 | 1.68 / 18.4 | 9 in the patent, element 5, asphere |
| 11 | 11.159 | 0.721 | air | 10 in the patent, asphere |
| 12 | -4.628 | 0.526 | 1.68 / 18.4 | 11 in the patent, element 6, asphere |
| 13 | -3.824 | 0.05 | air | 12 in the patent, asphere |
| 14 | 9.694 | 0.5 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 5.319 | 1.155 | air | 14 in the patent, asphere |
| 16 | -15.361 | 0.566 | 1.5444 / 55.82 | 15 in the patent, element 8, asphere |
| 17 | 16.124 | 0.4 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.625 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.18116 | 0.00050932 | -7.2953e-05 | 0.0002644 | -0.00012456 | 2.3814e-05 | -1.703e-06 |  |  |  |
| 3 | 2.8181 | -0.17532 | 0.21428 | -0.15362 | 0.072608 | -0.023602 | 0.005257 | -0.0007644 | 6.4904e-05 | -2.4257e-06 |
| 4 | -9.6363 | -0.17139 | 0.20786 | -0.1309 | 0.051395 | -0.013761 | 0.0027345 | -0.00040652 | 3.9396e-05 | -1.7627e-06 |
| 5 | -8.6012 | -0.066421 | 0.066628 | -0.021231 | -0.0043523 | 0.004664 | -0.000864 | -7.868e-05 | 4.0066e-05 | -3.3224e-06 |
| 6 | 10 | 0.022019 | -0.025976 | 0.036288 | -0.029841 | 0.014503 | -0.0041357 | 0.00067597 | -5.7937e-05 | 1.9636e-06 |
| 7 | 9.8496 | 0.10133 | -0.15497 | 0.13649 | -0.076618 | 0.029138 | -0.0074967 | 0.001238 | -0.00011767 | 4.8801e-06 |
| 8 | -5.9945 | 0.063273 | -0.17487 | 0.1755 | -0.10298 | 0.039856 | -0.010503 | 0.0018239 | -0.00018741 | 8.587e-06 |
| 9 | -4.5486 | -0.0055335 | -0.048781 | 0.054969 | -0.027495 | 0.0073445 | -0.0010356 | 6.1975e-05 |  |  |
| 10 | -20 | -0.016813 | -0.017595 | 0.011521 | -0.0035401 | 0.00034281 |  |  |  |  |
| 11 | -10 | -0.012907 | -0.014784 | 0.0091718 | -0.002997 | 0.00052372 | -5.5815e-05 | 4.9903e-06 |  |  |
| 12 | -1.9783 | 0.024872 | -0.03065 | 0.017884 | -0.0077303 | 0.0016885 | -3.7674e-05 | -5.4717e-05 | 7.2085e-06 |  |
| 13 | -4.819 | -0.012416 | 0.0017626 | -0.0040981 | 0.0041437 | -0.0024292 | 0.00075855 | -0.00012063 | 7.7199e-06 |  |
| 14 | -9.6507 | -0.096522 | 0.034262 | -0.016869 | 0.0078028 | -0.002783 | 0.00065138 | -8.5859e-05 | 4.7566e-06 |  |
| 15 | -9.8669 | -0.063234 | 0.019624 | -0.0065763 | 0.0016884 | -0.00025306 | 1.9002e-05 | -4.6907e-07 | -8.8144e-09 |  |
| 16 | 9.3086 | -0.03367 | 0.014381 | -0.0053916 | 0.0012344 | -0.0001471 | 6.9572e-06 | 1.9434e-07 | -3.1826e-08 | 8.8301e-10 |
| 17 | 0.30841 | -0.039305 | 0.013917 | -0.0045205 | 0.0010066 | -0.00014967 | 1.4917e-05 | -9.6589e-07 | 3.6431e-08 | -5.9747e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.088 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.625 | mm | 0.18 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- The stop is a row of its own in front of the lens in the patent, 1.033 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
- Focal length: the table gives 9.076 mm and the patent prints 9. Real rays focus sharply at the
  printed image plane.
