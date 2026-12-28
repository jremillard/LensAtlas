# Miniature camera lens, 5 elements, 3.47 mm, f/2.22

- lens: US9638894B2/embodiment-8
- source: US9638894B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 2.22
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.47 mm at f/2.22, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.242 | air | stop |
| 2 | 1.366 | 0.501 | 1.542 / 62.9 | element 1, asphere |
| 3 | 6.414 | 0.052 | air | asphere |
| 4 | 4.302 | 0.2 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.131 | 0.322 | air | asphere |
| 6 | 13.3 | 0.354 | 1.535 / 55.7 | element 3, asphere |
| 7 | -39.899 | 0.535 | air | asphere |
| 8 | 89.18 | 0.552 | 1.634 / 23.8 | element 4, asphere |
| 9 | 19.014 | 0.05 | air | asphere |
| 10 | 1.525 | 0.673 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.3 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.16323 | -1.0876E-02 | -1.6451E-02 | 2.6854E-01 | -7.0693E-01 | 1.9286E-01 | 1.3079E+00 | -1.2992E+00 |
| 3 | -71.612 | -3.0852E-01 | 1.2458E+00 | -2.8584E+00 | 4.2094E+00 | -3.7157E+00 | 5.6938E-01 | 7.4126E-01 |
| 4 | -90 | -4.129E-01 | 1.811E+00 | -4.23E+00 | 6.5275E+00 | -6.031E+00 | 1.3732E+00 | 1.0841E+00 |
| 5 | -32.346 | 1.2667E-01 | -8.557E-02 | 1.0694E+00 | -3.2633E+00 | 5.1541E+00 | -4.4698E+00 | 1.8733E+00 |
| 6 | -54.791 | -2.586E-01 | 1.8464E-01 | -6.6655E-01 | 1.4453E+00 | -1.6716E+00 | 6.2891E-01 | 3.7176E-01 |
| 7 | -1 | -1.6939E-01 | -1.8406E-01 | 5.7553E-01 | -1.2718E+00 | 1.7996E+00 | -1.4274E+00 | 5.3128E-01 |
| 8 | -68.947 | 1.7648E-01 | -3.8679E-01 | 3.6957E-01 | -3.092E-01 | 1.7369E-01 | -6.6809E-02 | 1.3231E-02 |
| 9 | -1 | 2.9994E-02 | -2.9738E-02 | -2.0176E-02 | 1.9483E-02 | -7.411E-03 | 1.5717E-03 | -1.444E-04 |
| 10 | -1.547 | -3.6316E-01 | 1.7962E-01 | -5.2579E-02 | 1.0588E-02 | -1.4414E-03 | 1.1839E-04 | -4.369E-06 |
| 11 | -1.633 | -2.6163E-01 | 1.4493E-01 | -6.4763E-02 | 1.9552E-02 | -3.5678E-03 | 3.5091E-04 | -1.4142E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.12 | mm | 0.057 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.69 | mm | 0.15 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -38.23 | mm | 0.306 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 305.38 | mm | 2.44 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 300.706): nearly powerless element, 305.38 printed vs
  300.7 from the rounded table.
