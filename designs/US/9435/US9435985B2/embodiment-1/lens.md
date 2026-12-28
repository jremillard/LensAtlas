# Wide-angle lens, 5 elements, 2.47 mm, f/2.65

- lens: US9435985B2/embodiment-1
- source: US9435985B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.47
- f_number: 2.65
- half_field_deg: 49.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.47 mm at f/2.65, with a half field of 49.1 degrees.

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
- Half field: 49.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.966 | 0.3 | 1.639 / 23.5 | element 1, asphere |
| 2 | 3.815 | 0.529 | air | asphere |
| 3 | infinity | 0.065 | air | stop |
| 4 | 5.33 | 0.55 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.139 | 0.341 | air | asphere |
| 6 | -2.276 | 0.274 | 1.65 / 21.5 | element 3, asphere |
| 7 | 9.791 | 0.05 | air | asphere |
| 8 | -19.65 | 1.075 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.771 | 0.161 | air | asphere |
| 10 | 1.468 | 0.422 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.579 | 0.65 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.8914 | 1.0644E-01 | -3.2463E-02 | 1.2713E-02 | 2.2405E-02 | -6.7421E-03 | -7.6764E-03 | 0 |
| 2 | -90 | 3.6654E-01 | -4.964E-01 | 7.72E-01 | -5.6495E-01 | 1.1875E-01 | -1.1341E-02 | 0 |
| 4 | -90 | -6.6463E-02 | -4.4187E-02 | -1.8314E+00 | 3.385E+00 | -6.1035E+00 | 0 | 0 |
| 5 | 4.9926 | -2.82E-01 | 3.7181E-01 | -2.365E+00 | 4.84E+00 | -4.6226E+00 | 0 | 0 |
| 6 | -3.6821 | -6.498E-01 | 1.9431E-01 | 6.8529E-02 | 2.3004E-01 | -3.7581E-02 | 0 | 0 |
| 7 | -90 | -3.6479E-01 | 6.3285E-02 | 3.3786E-01 | -3.2426E-01 | 9.3106E-02 | 0 | 0 |
| 8 | 75.934 | 9.6002E-03 | -4.2921E-01 | 9.2384E-01 | -1.0506E+00 | 7.2273E-01 | -2.9664E-01 | 5.5527E-02 |
| 9 | -2.1087 | -8.2755E-02 | 5.1528E-02 | -3.3782E-02 | 3.0382E-03 | 1.7468E-02 | -5.5967E-03 | 0 |
| 10 | -21.881 | -3.5287E-02 | -4.9412E-02 | 3.7224E-02 | -1.233E-02 | 2.3134E-03 | -2.3297E-04 | 9.5769E-06 |
| 11 | -3.6683 | -8.2366E-02 | 2.8479E-02 | -7.49E-03 | 1.235E-03 | -1.2526E-04 | 7.5613E-06 | -2.3096E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.47 | mm | 0.00988 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -710.22 | mm | 5.68 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.81 | mm | 0.0225 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -695.628): very weak meniscus element (printed
  -710.22, calc -695.6); rounded table values.
