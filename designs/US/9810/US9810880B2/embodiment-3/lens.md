# Miniature camera lens, 6 elements, 4.99 mm, f/2.25

- lens: US9810880B2/embodiment-3
- source: US9810880B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 2.25
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.99 mm at f/2.25, with a half field of 41.7 degrees.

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
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.422 | air | stop |
| 2 | 1.733 | 0.619 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.276 | 0.11 | air | asphere |
| 4 | 9.387 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.199 | 0.2 | air | asphere |
| 6 | infinity | 0.05 | air |  |
| 7 | 6.95 | 0.253 | 1.544 / 55.9 | element 3, asphere |
| 8 | 12.107 | 0.364 | air | asphere |
| 9 | 8.51 | 0.351 | 1.639 / 23.5 | element 4, asphere |
| 10 | 5.924 | 0.494 | air | asphere |
| 11 | 29.329 | 1.075 | 1.544 / 55.9 | element 5, asphere |
| 12 | -1.879 | 0.517 | air | asphere |
| 13 | -4.064 | 0.4 | 1.544 / 55.9 | element 6, asphere |
| 14 | 2.185 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11936 | -8.2449E-04 | 1.5721E-02 | -1.6845E-02 | 1.0522E-02 | -1.794E-04 | 0 | 0 |
| 3 | 7.8221 | -3.4379E-02 | 5.6453E-02 | -6.1367E-02 | 5.5659E-02 | -2.0779E-02 | 0 | 0 |
| 4 | -1 | -6.984E-02 | 1.1254E-01 | -7.469E-02 | 2.5242E-02 | 5.0194E-03 | -8.4522E-03 | 0 |
| 5 | -0.59078 | -3.8745E-02 | 1.1688E-01 | -1.0766E-01 | 1.1092E-01 | -7.2997E-02 | 2.4443E-02 | 0 |
| 7 | -30.079 | -3.6812E-02 | 1.1822E-02 | 2.0352E-02 | -9.0261E-02 | 9.4774E-02 | -2.9855E-02 | 0 |
| 8 | -13.264 | -6.0177E-02 | 7.9236E-02 | -9.6107E-02 | 5.3913E-02 | -9.0117E-03 | 1.4231E-04 | 0 |
| 9 | -36.847 | -1.3503E-01 | 1.2287E-01 | -1.2435E-01 | 1.0175E-01 | -5.3522E-02 | 1.5564E-02 | -1.9136E-03 |
| 10 | -75.488 | -8.7957E-02 | 4.4815E-02 | -2.7212E-02 | 1.6285E-02 | -5.5091E-03 | 9.2318E-04 | -6.2308E-05 |
| 11 | -2.3572 | -2.3423E-02 | -1.03E-02 | 2.2145E-03 | 5.8833E-04 | -2.0043E-04 | 1.9734E-05 | -6.5887E-07 |
| 12 | -3.7051 | 3.0629E-03 | -1.7389E-02 | 4.6903E-03 | 7.8721E-05 | -1.5372E-04 | 1.7274E-05 | -5.4822E-07 |
| 13 | -8.8531 | -8.7054E-02 | 2.1752E-02 | -1.7465E-03 | -3.5878E-05 | 1.458E-05 | -8.5546E-07 | 1.6115E-08 |
| 14 | -11.072 | -5.6755E-02 | 1.8146E-02 | -3.9012E-03 | 5.128E-04 | -4.0434E-05 | 1.7616E-06 | -3.2397E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.71 | mm | 0.0617 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 29.47 | mm | 0.236 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.21 | mm | 0.258 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
