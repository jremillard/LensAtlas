# Miniature camera lens, 6 elements, 4.51 mm, f/2

- lens: US11156803B2/embodiment-1
- source: US11156803B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.51
- f_number: 2
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.51 mm at f/2, with a half field of 40.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.455 | air | stop |
| 2 | 1.71 | 0.648 | 1.545 / 56.1 | element 1, asphere |
| 3 | 8.051 | 0.139 | air | asphere |
| 4 | 7.276 | 0.18 | 1.669 / 19.4 | element 2, asphere |
| 5 | 3.203 | 0.254 | air | asphere |
| 6 | infinity | 0.093 | air |  |
| 7 | -60.684 | 0.554 | 1.584 / 28.2 | element 3, asphere |
| 8 | -194.932 | 0.111 | air | asphere |
| 9 | 3.055 | 0.2 | 1.614 / 26 | element 4, asphere |
| 10 | 3.384 | 0.501 | air | asphere |
| 11 | 5.754 | 0.48 | 1.544 / 56 | element 5, asphere |
| 12 | -5.798 | 0.955 | air | asphere |
| 13 | -2.391 | 0.392 | 1.544 / 56 | element 6, asphere |
| 14 | 5.66 | 0.2 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.988 | 4.841E-02 | 1.6113E-02 | -2.5045E-02 | 2.9633E-02 | -1.5396E-02 | 3.7779E-03 | 0 |
| 3 | 38.953 | -4.1036E-02 | 7.501E-03 | 7.7597E-02 | -1.4416E-01 | 1.1031E-01 | -3.3033E-02 | 0 |
| 4 | -28.437 | -8.391E-02 | 1.5196E-01 | -6.8463E-02 | -4.6776E-02 | 7.0179E-02 | -2.7461E-02 | 0 |
| 5 | 2.8789 | -5.8574E-02 | 1.2305E-01 | -5.6366E-03 | -1.0768E-01 | 1.0925E-01 | -3.382E-02 | 0 |
| 7 | -90 | -2.7663E-02 | -2.7758E-02 | 2.6372E-02 | 3.2355E-03 | -2.721E-02 | 1.2337E-02 | 0 |
| 8 | 0 | -1.4016E-01 | 9.4232E-02 | -1.2384E-02 | -1.4382E-01 | 1.7053E-01 | -8.5214E-02 | 1.5787E-02 |
| 9 | 0.82054 | -3.3321E-01 | 3.4959E-01 | -3.6061E-01 | 3.8394E-01 | -3.7093E-01 | 2.3474E-01 | -8.2695E-02 |
| 10 | -9.2928 | -2.1809E-01 | 1.8638E-01 | -9.0018E-02 | 3.1393E-02 | -1.3291E-02 | 5.1979E-03 | -1.0717E-03 |
| 11 | -0.69746 | -1.6822E-02 | -5.6125E-02 | 8.6019E-02 | -7.0908E-02 | 3.5436E-02 | -1.1216E-02 | 2.1731E-03 |
| 12 | -32.655 | 2.0595E-02 | -4.5511E-02 | 5.2341E-02 | -3.0821E-02 | 1.0405E-02 | -2.151E-03 | 2.7151E-04 |
| 13 | -0.88802 | -7.2657E-02 | 2.2474E-02 | 6.8825E-03 | -4.637E-03 | 1.0878E-03 | -1.4076E-04 | 1.0676E-05 |
| 14 | -62.134 | -5.4409E-02 | 1.785E-02 | -4.3299E-03 | 7.8222E-04 | -1.0548E-04 | 9.0549E-06 | -3.9228E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 1.2088E-02 | 0 |
| 10 | 8.0319E-05 | 0 |
| 11 | -2.3176E-04 | 1.0321E-05 |
| 12 | -1.9313E-05 | 5.9512E-07 |
| 13 | -4.4695E-07 | 8.0063E-09 |
| 14 | 4.615E-09 | 9.5538E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.51 | mm | 0.018 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.7 | mm | 0.0696 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -151.05 | mm | 1.21 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 41.6 | mm | 0.333 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.39 | mm | 0.0431 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.04 | mm | 0.0243 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
