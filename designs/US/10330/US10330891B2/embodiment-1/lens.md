# Wide-angle lens, 6 elements, 2.55 mm, f/2.01

- lens: US10330891B2/embodiment-1
- source: US10330891B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.55
- f_number: 2.01
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.55 mm at f/2.01, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.706 | 0.41 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.524 | 0.115 | air | asphere |
| 3 | infinity | 0.086 | air | stop |
| 4 | -10.627 | 0.375 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.167 | 0.03 | air | asphere |
| 6 | 10.245 | 0.253 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.863 | 0.124 | air | asphere |
| 8 | 5.209 | 0.31 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.872 | 0.177 | air | asphere |
| 10 | -2.083 | 0.769 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.75 | 0.04 | air | asphere |
| 12 | 2.671 | 0.65 | 1.639 / 23.5 | element 6, asphere |
| 13 | 0.895 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.146 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.21503 | 1.1821E-02 | -2.054E-01 | 5.7854E-01 | -1.1254E+00 | 6.4609E-01 | 0 | 0 |
| 2 | -41.194 | 5.2079E-02 | -1.9113E-01 | -5.2187E-01 | 8.2953E-01 | 0 | 0 | 0 |
| 4 | 28.63 | -1.0225E-01 | -1.2111E-01 | -6.3395E-01 | 1.1538E+00 | 0 | 0 | 0 |
| 5 | -3.029 | -4.3988E-01 | 5.5237E-01 | -8.0659E-01 | -4.1537E-01 | 1.7554E+00 | 0 | 0 |
| 6 | -80.646 | -3.9665E-01 | 3.507E-01 | -1.0721E+00 | 1.2561E+00 | -1.1404E+00 | 0 | 0 |
| 7 | -42.57 | -7.988E-02 | -3.2864E-01 | 8.9033E-01 | -1.7592E+00 | 1.8516E+00 | -7.3046E-01 | 0 |
| 8 | -27.75 | -5.2751E-01 | 8.5435E-01 | -3.133E+00 | 5.7928E+00 | -4.4041E+00 | 1.1877E+00 | 0 |
| 9 | -52.152 | -2.2104E-01 | 5.8019E-01 | -1.7138E+00 | 2.7937E+00 | -2.2632E+00 | 6.7015E-01 | 0 |
| 10 | -0.25511 | -1.6243E-01 | 9.8539E-01 | -2.3748E+00 | 4.128E+00 | -4.2626E+00 | 2.1576E+00 | -4.1133E-01 |
| 11 | -1.3586 | -6.4929E-02 | 3.2264E-01 | -9.7532E-01 | 1.2893E+00 | -8.037E-01 | 2.4447E-01 | -2.955E-02 |
| 12 | -89.787 | 5.5725E-02 | -2.3245E-01 | 2.0188E-01 | -7.972E-02 | 8.4974E-03 | 2.1875E-03 | -4.2083E-04 |
| 13 | -5.3378 | -5.8715E-02 | -2.7284E-03 | 1.3158E-02 | -5.8094E-03 | 1.1667E-03 | -1.1754E-04 | 4.8616E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.55 | mm | 0.0102 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.93 | mm | 0.0394 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.55 | mm | 0.0764 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.36 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.46 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
