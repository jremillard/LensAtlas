# Miniature camera lens, 7 elements, 4.11 mm, f/1.46

- lens: US10310227B2/embodiment-5
- source: US10310227B2
- example: Embodiment 5, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 1.46
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 4.11 mm at f/1.46, with a half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.58 | air | stop |
| 2 | 2.04 | 0.71 | 1.534 / 55.9 | element 1, asphere |
| 3 | 8.647 | 0.208 | air | asphere |
| 4 | 3.135 | 0.2 | 1.671 / 19.3 | element 2, asphere |
| 5 | 1.737 | 0.066 | air | asphere |
| 6 | 2.921 | 0.524 | 1.559 / 40.4 | element 3, asphere |
| 7 | 32.258 | 0 | air | asphere |
| 8 | infinity | 0.274 | air |  |
| 9 | 28.236 | 0.2 | 1.634 / 23.8 | element 4, asphere |
| 10 | 17.214 | 0.298 | air | asphere |
| 11 | -19.846 | 0.671 | 1.534 / 55.9 | element 5, asphere |
| 12 | -3.227 | 0.074 | air | asphere |
| 13 | 8.162 | 0.466 | 1.534 / 55.9 | element 6, asphere |
| 14 | 11.882 | 0.634 | air | asphere |
| 15 | 168.979 | 0.238 | 1.534 / 55.9 | element 7, asphere |
| 16 | 1.583 | 0.2 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.34676 | 3.3401E-03 | 4.0881E-04 | 1.044E-02 | -1.9707E-02 | 1.7883E-02 | -7.6123E-03 | 1.3232E-03 |
| 3 | -5.5111 | -1.0873E-02 | 4.377E-02 | -7.7076E-02 | 9.1328E-02 | -6.2509E-02 | 2.3306E-02 | -3.6057E-03 |
| 4 | -0.4 | -1.5294E-01 | 2.0546E-01 | -3.2025E-01 | 3.6043E-01 | -2.4853E-01 | 9.2065E-02 | -1.4278E-02 |
| 5 | -0.60517 | -1.7869E-01 | 3.068E-01 | -4.9409E-01 | 4.7116E-01 | -2.4683E-01 | 6.2472E-02 | -5.7622E-03 |
| 6 | -6.8499 | 2.8887E-03 | 1.2962E-01 | -2.1506E-01 | 1.2929E-01 | 1.6257E-02 | -4.1725E-02 | 1.1374E-02 |
| 7 | -57.411 | -4.0137E-02 | 2.6369E-02 | -3.0396E-02 | 3.7709E-02 | -4.7128E-02 | 3.6547E-02 | -1.0118E-02 |
| 9 | -6.0793 | -1.7788E-01 | -5.0725E-02 | 1.941E-01 | -2.7272E-01 | 2.2408E-01 | -9.3723E-02 | 1.5845E-02 |
| 10 | -0.000071763 | -1.5303E-01 | -3.2481E-02 | 2.875E-02 | 1.3676E-01 | -2.7587E-01 | 2.4746E-01 | -1.106E-01 |
| 11 | -46.232 | 2.1835E-02 | -9.0723E-02 | -7.4738E-02 | 3.5803E-01 | -5.658E-01 | 5.0794E-01 | -2.7305E-01 |
| 12 | -10.807 | 1.849E-01 | -7.9611E-01 | 1.2594E+00 | -1.273E+00 | 8.919E-01 | -4.3954E-01 | 1.4434E-01 |
| 13 | -36.614 | 2.3691E-01 | -8.8495E-01 | 1.2383E+00 | -1.2056E+00 | 8.9657E-01 | -4.809E-01 | 1.658E-01 |
| 14 | -5.511 | 7.1008E-02 | -1.5853E-01 | 3.9023E-03 | 1.187E-01 | -9.6135E-02 | 3.6153E-02 | -7.4099E-03 |
| 15 | -89.979 | -4.6763E-01 | 7.0728E-01 | -9.1531E-01 | 7.4519E-01 | -3.6584E-01 | 1.0904E-01 | -1.9339E-02 |
| 16 | -19.379 | -8.9838E-02 | 6.1981E-02 | -5.2482E-02 | 3.2048E-02 | -1.1927E-02 | 2.6633E-03 | -3.5034E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 2.0418E-02 | 0 |
| 11 | 8.0609E-02 | -1.0144E-02 |
| 12 | -2.8021E-02 | 2.3925E-03 |
| 13 | -3.2032E-02 | 2.6105E-03 |
| 14 | 8.0913E-04 | -3.7411E-05 |
| 15 | 1.8806E-03 | -7.7381E-05 |
| 16 | 2.5067E-05 | -7.5281E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.82 | mm | 0.0386 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.16 | mm | 0.0493 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.71 | mm | 0.0457 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -70.05 | mm | 0.56 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.12 | mm | 0.057 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 46.8 | mm | 0.374 | printed | TABLE-US-00016 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
