# Miniature camera lens, 5 elements, 6.3 mm, f/2.8

- lens: US8335043B2/table-7
- source: US8335043B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.8
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image taking optical system". It
has 5 elements and 8 aspheric surfaces. The focal length is 6.3 mm at f/2.8, with a half field of
39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.881319 | 1.601 | 1.543 / 56.5 | element 1, asphere |
| 2 | 1.162714 | 1.665 | air | asphere |
| 3 | 14.305028 | 0.577 | 1.544 / 55.9 | element 2, asphere |
| 4 | -944.672579 | 0.087 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 2.913857 | 1.053 | 1.517 / 64.2 | element 3 |
| 7 | -3.178829 | 0.229 | air |  |
| 8 | -13.781118 | 0.771 | 1.65 / 21.4 | element 4, asphere |
| 9 | 5.468007 | 0.967 | air | asphere |
| 10 | 3.255871 | 0.885 | 1.514 / 56.8 | element 5, asphere |
| 11 | 2.817421 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.1026 | 3.82257E-02 | -7.62674E-03 | 5.03862E-04 | -1.78612E-05 |
| 2 | -1.26088 | 3.47337E-02 | -1.00008E-02 | 2.2862E-03 | 4.86611E-04 |
| 3 | 48.0563 | 1.20676E-02 | 3.48475E-03 | 3.02566E-03 | -3.39618E-04 |
| 4 | -90 | 1.33734E-03 | 9.51573E-03 | -3.49397E-03 | 2.45173E-03 |
| 8 | 78.9805 | -4.42173E-02 | -2.93712E-03 | 3.13982E-03 | 2.26982E-04 |
| 9 | -68.4455 | -9.23685E-03 | -7.96069E-03 | 2.29393E-03 | -1.90621E-05 |
| 10 | -56.3255 | -1.55171E-02 | 4.59552E-03 | -8.30147E-04 | -2.61913E-06 |
| 11 | -100 | -7.39478E-02 | 1.7838E-02 | -2.06466E-03 | 1.15543E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -25.46 | mm | 0.204 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.9 | mm | 0.207 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.93 | mm | 0.0474 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -129.4 | mm | 1.04 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -25.9573): the printed radii, thickness 1.601 and
  index 1.543 give -25.96, not -25.46.
