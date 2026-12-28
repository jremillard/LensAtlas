# Miniature camera lens, 6 elements, 5.52 mm, f/2.39

- lens: US11137577B2/embodiment-5
- source: US11137577B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.39
- half_field_deg: 27.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.52 mm at f/2.39, with a half field of 27.2 degrees.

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
- Half field: 27.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.53 | air | stop |
| 2 | 1.531 | 0.809 | 1.545 / 56.1 | element 1, asphere |
| 3 | -29.768 | 0.199 | air | asphere |
| 4 | -12.456 | 0.15 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.106 | 0.352 | air | asphere |
| 6 | infinity | 0.239 | air |  |
| 7 | -200 | 0.21 | 1.68 / 18.4 | element 3, asphere |
| 8 | -17.222 | 1.08 | air | asphere |
| 9 | 2.97 | 0.484 | 1.544 / 56 | element 4, asphere |
| 10 | 1.599 | 0.25 | air | asphere |
| 11 | 10.601 | 0.6 | 1.614 / 26 | element 5, asphere |
| 12 | -200 | 0.19 | air | asphere |
| 13 | -3.029 | 0.3 | 1.642 / 22.5 | element 6, asphere |
| 14 | -5.195 | 0.2 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.146 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2995 | 1.2753E-02 | -4.4705E-03 | 1.8988E-02 | -1.4503E-02 | 6.3436E-03 | 0 | 0 |
| 3 | 39.824 | 1.3774E-02 | 3.5003E-02 | -4.5971E-02 | 3.5448E-02 | -1.1857E-02 | 0 | 0 |
| 4 | -60.193 | 1.5872E-02 | 1.5011E-01 | -2.1889E-01 | 1.5261E-01 | -5.3257E-02 | 0 | 0 |
| 5 | -28.538 | 1.3064E-01 | 8.1066E-02 | -1.4776E-01 | 2.4142E-01 | -1.8664E-01 | 6.2724E-02 | 0 |
| 7 | -99 | -1.6825E-01 | 1.899E-01 | -1.4602E-01 | 3.1054E-01 | -2.5167E-01 | 6.3201E-02 | 0 |
| 8 | -99 | -1.5614E-01 | 1.8109E-01 | -1.0968E-01 | 1.6128E-01 | -7.1181E-02 | 0 | 0 |
| 9 | -2.0925 | -2.3395E-01 | 1.4141E-01 | -1.9625E-01 | 1.7373E-01 | -8.0554E-02 | 1.8842E-02 | -1.7453E-03 |
| 10 | -8.9661 | -7.2431E-02 | 2.4968E-04 | 6.663E-04 | 8.3436E-03 | -7.1291E-03 | 2.5411E-03 | -4.3139E-04 |
| 11 | -98.362 | -1.0247E-01 | 7.3516E-02 | -1.0326E-02 | -1.0689E-02 | 5.7661E-03 | -1.2253E-03 | 1.2294E-04 |
| 12 | -99 | 3.1757E-02 | -4.3046E-02 | 2.9727E-02 | -1.299E-02 | 3.0553E-03 | -3.5427E-04 | 1.6008E-05 |
| 13 | -20.06 | 5.1602E-02 | -8.355E-03 | -1.8489E-03 | 8.9884E-04 | -1.2705E-04 | 6.1767E-06 | 0 |
| 14 | -55.96 | -9.6956E-02 | 7.4041E-02 | -2.1285E-02 | 3.1607E-03 | -2.4564E-04 | 7.9157E-06 | 0 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 2.849E-05 |
| 11 | -4.8082E-06 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 27.7 | mm | 0.222 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.27 | mm | 0.0582 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.42 | mm | 0.131 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -11.97 | mm | 0.0958 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
