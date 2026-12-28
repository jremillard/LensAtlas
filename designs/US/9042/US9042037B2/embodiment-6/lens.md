# Miniature camera lens, 4 elements, 2.1 mm, f/2.2

- lens: US9042037B2/embodiment-6
- source: US9042037B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.2
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.1 mm at f/2.2, with a half field of
39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.111 | air | stop |
| 2 | 1.92 | 0.794 | 1.514 / 56.8 | element 1, asphere |
| 3 | -2.239 | 0.311 | air | asphere |
| 4 | -0.559 | 0.276 | 1.639 / 23.5 | element 2, asphere |
| 5 | -0.599 | 0.05 | air | asphere |
| 6 | -2 | 0.683 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.591 | 0.186 | air | asphere |
| 8 | -1.669 | 0.25 | 1.639 / 23.5 | element 4, asphere |
| 9 | 1.278 | 0.5 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.8227 | 2.7932E-02 | -2.4028E-02 | -8.234E-01 | 9.7429E-01 | 2.284E+00 | -8.3076E+00 | -3.1123E-01 |
| 3 | 4.839 | -1.7059E-01 | -1.1092E-01 | 1.569E-01 | -7.5909E-01 | -5.5187E-01 | 3.1038E+00 | -2.5943E+00 |
| 4 | -1.4234 | 9.989E-02 | -1.2248E-01 | -1.6176E+00 | 6.2628E+00 | -7.991E+00 | 1.9248E-01 | 4.1815E+00 |
| 5 | -3.1562 | 8.2149E-01 | -2.3047E+00 | 2.203E+00 | 2.6451E-01 | -1.1796E+00 | -3.4317E-01 | 5.9502E-01 |
| 6 | -27.975 | 1.3593E+00 | -3.7996E+00 | 7.5456E+00 | -1.155E+01 | 1.1823E+01 | -7.1848E+00 | 1.9175E+00 |
| 7 | -2.9341 | 1.4993E-01 | 1.2121E+00 | -2.4073E+00 | 9.454E-01 | 1.1908E+00 | -1.3573E+00 | 4.1158E-01 |
| 8 | -9.8833 | 1.6481E+00 | -3.8893E+00 | 5.6239E+00 | -5.6845E+00 | 3.5408E+00 | -1.1795E+00 | 1.6014E-01 |
| 9 | -1.7507 | 2.5995E-01 | -6.9828E-01 | 6.1237E-01 | -3.19E-01 | 1.0533E-01 | -2.0069E-02 | 1.6508E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.15 | mm | 0.0172 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.82 | mm | 0.0626 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.34 | mm | 0.0107 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 7.75106): steep meniscus (printed 7.82, calc 7.75),
  sensitive to 3-decimal radii.
