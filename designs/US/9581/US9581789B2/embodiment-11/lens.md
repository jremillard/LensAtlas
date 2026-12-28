# Miniature camera lens, 5 elements, 5.53 mm, f/3.2

- lens: US9581789B2/embodiment-11
- source: US9581789B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 3.2
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.53 mm at f/3.2, with a half field of 21.1 degrees.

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
- Half field: 21.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.374 | 0.758 | 1.544 / 55.9 | element 1, asphere |
| 2 | 45.995 | 0.031 | air | asphere |
| 3 | infinity | 0.019 | air | stop |
| 4 | 82.637 | 0.361 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.876 | 0.277 | air | asphere |
| 6 | -26.613 | 0.494 | 1.639 / 23.5 | element 3, asphere |
| 7 | -11.291 | 0.059 | air | asphere |
| 8 | -9.114 | 0.359 | 1.514 / 56.8 | element 4, asphere |
| 9 | 88.675 | 1.278 | air | asphere |
| 10 | -2.757 | 0.479 | 1.535 / 55.7 | element 5, asphere |
| 11 | -24.528 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.7654 | 2.5795E-01 | -2.4849E-01 | 2.4507E-01 | -1.9675E-01 | 9.1014E-02 | -2.7595E-02 |
| 2 | -35.082 | -1.0447E-01 | 1.2135E-01 | -3.7799E-02 | -8.4338E-02 | 4.3908E-02 | -5.5258E-03 |
| 4 | 10.254 | -1.804E-02 | 1.5924E-01 | 6.0597E-01 | -2.5529E+00 | 3.5472E+00 | -1.7504E+00 |
| 5 | -0.23143 | 1.3401E-01 | 9.1214E-02 | 1.3194E+00 | -5.0213E+00 | 9.3781E+00 | -6.3257E+00 |
| 6 | 45.106 | -1.4119E-01 | 3.1697E-01 | -3.2851E-01 | 7.7854E-01 | -5.2973E-01 | 0 |
| 7 | -1.7476 | -3.7925E-01 | 1.4551E+00 | -3.6285E+00 | 4.8626E+00 | -2.4732E+00 | 0 |
| 8 | -34.179 | -1.8349E-01 | 1.1412E+00 | -2.74E+00 | 1.7387E+00 | 1.6776E+00 | -1.8365E+00 |
| 9 | 90 | 1.5514E-01 | 1.8665E-01 | -9.4354E-01 | 1.1952E+00 | -6.7143E-01 | 1.4435E-01 |
| 10 | -31.616 | -2.1533E-01 | 1.6816E-01 | -5.5603E-02 | 1.2342E-03 | -1.8231E-03 | 1.18E-03 |
| 11 | -0.99922 | -9.7426E-02 | 2.4235E-02 | 1.2008E-02 | -9.8865E-03 | 1.8653E-03 | -9.5914E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.0221 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.66 | mm | 0.0373 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.31 | mm | 0.242 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.07 | mm | 0.129 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
