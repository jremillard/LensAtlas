# Miniature camera lens, 6 elements, 4.05 mm, f/2.35

- lens: US9671588B2/embodiment-4
- source: US9671588B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2.35
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.05 mm at f/2.35, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.983 | 0.483 | 1.639 / 23.5 | element 1, asphere |
| 2 | 1.616 | 0.216 | air | asphere |
| 3 | infinity | -0.054 | air | stop |
| 4 | 1.603 | 0.635 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.774 | 0.05 | air | asphere |
| 6 | -8.904 | 0.265 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.364 | 0.476 | air | asphere |
| 8 | -76.136 | 0.549 | 1.639 / 23.5 | element 4, asphere |
| 9 | -10.908 | 0.232 | air | asphere |
| 10 | -3.216 | 0.45 | 1.56 / 48 | element 5, asphere |
| 11 | -0.939 | 0.11 | air | asphere |
| 12 | -10.24 | 0.457 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.128 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.57523 | -3.7779E-02 | 9.2238E-03 | -1.2136E-02 | 1.0602E-02 | -3.5836E-03 | -1.642E-06 | -5.0985E-07 |
| 2 | -2.1481 | -8.5995E-02 | 2.3775E-02 | -3.6991E-02 | 3.6436E-02 | 4.6081E-07 | 9.3737E-10 | 3.2671E-10 |
| 4 | -5.1057 | 3.7763E-02 | -7.671E-02 | -8.6875E-02 | 3.952E-02 | -1.7005E-07 | -2.4239E-08 | -3.5042E-09 |
| 5 | -2.0516 | 6.4233E-02 | -3.5241E-01 | 2.6822E-01 | -7.1191E-02 | -3.7222E-05 | 2.6821E-08 | 5.0416E-09 |
| 6 | -71.165 | 6.5837E-02 | -3.2167E-01 | 4.1527E-01 | -1.5582E-01 | 9.5053E-03 | 3.5253E-05 | 6.9823E-09 |
| 7 | 3.7642 | -9.9342E-03 | -9.687E-03 | -1.8667E-02 | 2.2647E-01 | -3.7548E-01 | 2.4673E-01 | -5.7653E-02 |
| 8 | 89.919 | 1.5752E-02 | -3.5756E-01 | 9.4123E-01 | -1.5526E+00 | 1.4931E+00 | -7.757E-01 | 1.6501E-01 |
| 9 | -20.465 | 5.1742E-02 | -3.6773E-01 | 5.9434E-01 | -6.0723E-01 | 4.0608E-01 | -1.5902E-01 | 2.6042E-02 |
| 10 | 2.9303 | -1.5154E-01 | 1.1369E-01 | -1.4877E-01 | 2.3795E-01 | -1.5071E-01 | 3.3077E-02 | -9.6229E-04 |
| 11 | -2.7882 | -1.0657E-01 | 6.2159E-02 | 3.7236E-02 | -4.433E-02 | 1.8291E-02 | -3.792E-03 | 3.231E-04 |
| 12 | 10.183 | -3.9771E-02 | 7.8334E-02 | -7.7804E-02 | 3.5295E-02 | -8.0761E-03 | 9.2581E-04 | -4.2687E-05 |
| 13 | -5.4912 | -1.0047E-01 | 6.2075E-02 | -2.8959E-02 | 8.2981E-03 | -1.4363E-03 | 1.3625E-04 | -5.3431E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -28.07 | mm | 0.225 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.79 | mm | 0.0303 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.86 | mm | 0.159 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.87 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
