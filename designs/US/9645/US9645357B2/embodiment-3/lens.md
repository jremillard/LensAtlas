# Miniature camera lens, 6 elements, 4.572 mm, f/1.6

- lens: US9645357B2/embodiment-3
- source: US9645357B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.572
- f_number: 1.6
- half_field_deg: 40.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.572 mm at
f/1.6, with a half field of 40.01 degrees.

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
- Half field: 40.007 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.028 | air | stop |
| 2 | 3.349506148 | 0.586 | 1.565 / 54.5 | element 1, asphere |
| 3 | -14.1944866 | 0.112 | air | asphere |
| 4 | 3.513736031 | 0.23 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.273980151 | 0.792 | air | asphere |
| 6 | -2.937749329 | 0.23 | 1.632 / 23.4 | element 3, asphere |
| 7 | -5.485288445 | 0.05 | air | asphere |
| 8 | 8.951329782 | 0.598 | 1.565 / 58 | element 4, asphere |
| 9 | -10.24098253 | 0.122 | air | asphere |
| 10 | -7.555047552 | 2.524 | 1.565 / 58 | element 5, asphere |
| 11 | -1.363895967 | 0.05 | air | asphere |
| 12 | 3.712790699 | 0.825 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.022774784 | 1 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.13 |  |
| 15 | infinity | 0.376 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.081869 | 4.039353E-03 | 6.769369E-04 | -7.540334E-04 | 3.718752E-04 | 0 | 0 |
| 3 | 50 | 3.159991E-02 | -1.04561E-02 | 2.526804E-03 | 6.638899E-05 | 0 | 0 |
| 4 | -22.37089 | -1.401848E-03 | -5.797617E-03 | 4.742299E-04 | 5.740184E-04 | 0 | 0 |
| 5 | -9.38738 | -1.160741E-02 | -4.928753E-03 | -1.070303E-03 | 3.618635E-04 | 0 | 0 |
| 6 | -6.242281 | -3.090551E-03 | -6.399425E-03 | -3.618382E-03 | 8.294388E-05 | 0 | 0 |
| 7 | 4.540183 | 3.461925E-02 | -4.887575E-04 | -1.159724E-04 | -7.67556E-05 | 0 | 0 |
| 8 | -50 | -2.42835E-02 | 5.012202E-03 | -4.24391E-04 | 9.955141E-06 | 0 | 0 |
| 9 | 21.4547 | -3.214974E-02 | 1.288848E-03 | 6.045645E-04 | 1.602566E-04 | 0 | 0 |
| 10 | 7.838327 | -8.409155E-03 | -5.700005E-04 | 9.756202E-04 | 2.050466E-04 | -8.26664E-05 | 6.502298E-06 |
| 11 | -3.404911 | -1.617007E-02 | 8.681852E-04 | 2.760201E-05 | -3.558195E-05 | 4.063189E-06 | -3.122875E-08 |
| 12 | -32.43002 | -5.505504E-03 | -3.218603E-03 | 4.274671E-04 | -4.483038E-06 | -1.113874E-06 | 9.7553E-10 |
| 13 | -4.071112 | -8.140907E-03 | 1.10733E-04 | 3.597533E-05 | -5.224011E-06 | 2.134032E-07 | -3.32753E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.572 | mm | 0.0183 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.839 | mm | 0.0387 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.907 | mm | 0.0873 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.294 | mm | 0.0824 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.523 | mm | 0.0682 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.559 | mm | 0.0205 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.715 | mm | 0.0217 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.007 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
