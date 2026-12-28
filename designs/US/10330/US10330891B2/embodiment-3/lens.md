# Wide-angle lens, 6 elements, 2.42 mm, f/2.08

- lens: US10330891B2/embodiment-3
- source: US10330891B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.42
- f_number: 2.08
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.42 mm at f/2.08, with a half field of 50 degrees.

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
| 1 | 1.838 | 0.41 | 1.583 / 30.2 | element 1, asphere |
| 2 | 2.33 | 0.08 | air | asphere |
| 3 | infinity | 0.061 | air | stop |
| 4 | 19.997 | 0.489 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.44 | 0.037 | air | asphere |
| 6 | -2.072 | 0.245 | 1.66 / 20.4 | element 3, asphere |
| 7 | -59.685 | 0.04 | air | asphere |
| 8 | 1.661 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.958 | 0.3 | air | asphere |
| 10 | -1.423 | 0.911 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.622 | 0.04 | air | asphere |
| 12 | 2.16 | 0.513 | 1.66 / 20.4 | element 6, asphere |
| 13 | 0.75 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.4104 | 1.1849E-03 | -7.1697E-02 | 1.6103E-01 | -4.2626E-01 | 3.0761E-01 | 0 | 0 |
| 2 | -41.194 | 3.3925E-01 | -9.1908E-01 | 7.9104E-01 | 4.7133E-02 | 0 | 0 | 0 |
| 4 | 28.63 | -1.2712E-01 | 4.1987E-02 | -1.2863E+00 | 7.4883E-01 | 0 | 0 | 0 |
| 5 | -3.029 | 6.0745E-01 | -7.0356E+00 | 2.2785E+01 | -3.7683E+01 | 2.4245E+01 | 0 | 0 |
| 6 | -80.646 | 3.9315E-01 | -4.9663E+00 | 1.4824E+01 | -2.329E+01 | 1.3866E+01 | 0 | 0 |
| 7 | -42.57 | 1.8559E-01 | -1.4987E+00 | 3.8013E+00 | -5.6249E+00 | 4.2272E+00 | -1.2202E+00 | 0 |
| 8 | -27.75 | -2.7542E-01 | -3.5241E-01 | 1.3011E-02 | 1.1294E+00 | -1.026E+00 | 2.671E-01 | 0 |
| 9 | -46.178 | 1.049E-01 | -6.0762E-01 | 8.1641E-01 | -4.6334E-01 | 2.7296E-03 | 5.0326E-02 | 0 |
| 10 | -1.4644 | -2.2235E-01 | 1.1285E+00 | -1.7177E+00 | 1.814E+00 | -1.4254E+00 | 6.3181E-01 | -1.0989E-01 |
| 11 | -1.3332 | 1.8391E-01 | -3.5907E-01 | 3.3578E-01 | -2.3879E-01 | 1.6147E-01 | -6.3101E-02 | 9.3837E-03 |
| 12 | -89.787 | 1.7665E-01 | -2.1985E-01 | 1.2665E-01 | -4.2096E-02 | 7.5311E-03 | -5.8985E-04 | 6.5861E-06 |
| 13 | -7.0448 | 3.9007E-02 | -6.0589E-02 | 3.034E-02 | -8.3487E-03 | 1.2837E-03 | -1.0335E-04 | 3.3717E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.42 | mm | 0.00968 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.4 | mm | 0.0912 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.49 | mm | 0.0199 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.26 | mm | 0.0261 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.12 | mm | 0.121 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
