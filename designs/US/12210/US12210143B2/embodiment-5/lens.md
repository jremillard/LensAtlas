# Zoom lens, 5 elements, 9.7 to 14.49 mm, f/2.95 to 4.23

- lens: US12210143B2/embodiment-5
- source: US12210143B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.7 to 14.49
- f_number: 2.95 to 4.23
- half_field_deg: 15.2 to 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Image system lens assembly, image
capturing unit and electronic device". It has 5 elements and 8 aspheric surfaces. The focal length
is 9.7 to 14.49 mm at f/2.95 to 4.23, with a half field of 15.2 to 9.8 degrees. The table gives 2
positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 9.7 | 2.95 | 15.2 | 3.167 | 4.458 | 1.09 |
| 2 | 14.49 | 4.23 | 9.8 | 1.075 | 0.05 | 7.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.7693 | 1.8 | 1.545 / 56.1 | element 1, asphere |
| 2 | -211.4165 | 0.643 | air | asphere |
| 3 | 8.9657 | 1 | 1.614 / 25.6 | element 2, asphere |
| 4 | 4.2422 | d4 | air | asphere |
| 5 | infinity | 0.286 | air | stop |
| 6 | 11.9174 | 1.849 | 1.804 / 46.5 | element 3 |
| 7 | -11.9174 | d7 | air |  |
| 8 | 6.4529 | 1.5 | 1.669 / 19.5 | element 4, asphere |
| 9 | 3.609 | 0.176 | air | asphere |
| 10 | 3.6029 | 0.72 | 1.534 / 56 | element 5, asphere |
| 11 | 3.3972 | d11 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.2103 | -1.38731E-03 | -2.43603E-04 | -1.14746E-04 | 3.11121E-05 | -4.1187E-06 | 3.13554E-07 | -1.01313E-08 |
| 2 | 99 | 8.86289E-03 | -4.0566E-03 | 9.22432E-05 | 1.46939E-04 | -3.24398E-05 | 3.31848E-06 | -1.73265E-07 |
| 3 | 2.20286 | 2.19075E-02 | -7.98207E-03 | 1.65412E-03 | -4.22224E-04 | 9.84309E-05 | -1.31362E-05 | 7.67382E-07 |
| 4 | -0.496738 | 1.62054E-02 | -5.91768E-03 | 2.08999E-03 | -1.03485E-03 | 3.51566E-04 | -6.29155E-05 | 4.4544E-06 |
| 8 | -25.0913 | 1.05561E-02 | -1.80418E-03 | 5.16608E-04 | -1.2293E-04 | 1.28798E-05 | -4.66719E-07 | 0 |
| 9 | -14.238 | 7.71608E-03 | 1.5016E-02 | -6.95114E-03 | 1.75543E-03 | -2.48891E-04 | 1.42197E-05 | 0 |
| 10 | 0.778432 | -5.28126E-02 | 4.38757E-02 | -2.22421E-02 | 7.14817E-03 | -1.42374E-03 | 1.63351E-04 | -8.43027E-06 |
| 11 | -6.34345 | -3.31361E-03 | 1.0149E-02 | -9.02586E-03 | 4.11129E-03 | -1.07841E-03 | 1.57944E-04 | -9.74716E-06 |

| surface | A18 |
|---|---|
| 1 | 0 |
| 2 | 3.6959E-09 |
| 3 | -9.90561E-09 |
| 4 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 22.16 | mm | 0.177 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.26 | mm | 0.114 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.67 | mm | 0.0614 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.52 | mm | 0.124 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 508.78 | mm | 4.07 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 14.49 | mm | 0.058 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens; the states with the object at infinity are given.
