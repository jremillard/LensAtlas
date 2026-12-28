# Wide-angle lens, 6 elements, 1.924 mm, f/2

- lens: US9897782B1/embodiment-1
- source: US9897782B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.924
- f_number: 2
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens system with
a wide field of view". It has 6 elements and 12 aspheric surfaces. The focal length is 1.924 mm at
f/2, with a half field of 51.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.602 | 0.997 | 1.535 / 56 | element 1, asphere |
| 3 | 1.128 | 1.487 | air | asphere |
| 4 | 8.536 | 0.948 | 1.635 / 23.9 | element 2, asphere |
| 5 | -18.448 | 0.569 | air | asphere |
| 6 | infinity | -0.051 | air | stop |
| 7 | 2.284 | 0.752 | 1.535 / 56 | element 3, asphere |
| 8 | -1.887 | 0.067 | air | asphere |
| 9 | -10.374 | 0.499 | 1.635 / 23.9 | element 4, asphere |
| 10 | 1.749 | 0.102 | air | asphere |
| 11 | 3.059 | 1.181 | 1.535 / 56 | element 5, asphere |
| 12 | -1.647 | 0.267 | air | asphere |
| 13 | 6.994 | 0.83 | 1.635 / 23.9 | element 6, asphere |
| 14 | 1.722 | 0.837 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.8183 | 2.2103E-03 | 2.0892E-04 | -9.9356E-06 | -2.3417E-07 |
| 3 | -0.78124 | 8.7666E-03 | 3.7065E-03 | 1.0233E-03 | -2.0247E-04 |
| 4 | -29.968 | -2.735E-02 | -1.4394E-02 | 7.1462E-03 | -9.428E-04 |
| 5 | 76.186 | -5.1268E-02 | 1.2007E-02 | 7.4042E-04 | -2.3212E-04 |
| 7 | -4.4309 | -5.8063E-03 | -3.0707E-02 | 5.7394E-03 | -1.1363E-01 |
| 8 | 1.8221 | 9.0986E-02 | -1.2216E-01 | 3.7606E-02 | -2.1594E-02 |
| 9 | 30.544 | -9.2739E-02 | 8.3309E-02 | -1.6525E-01 | 1.0811E-01 |
| 10 | -9.4289 | 2.129E-02 | 2.6802E-03 | 1.9547E-03 | 4.5367E-05 |
| 11 | -1.7273 | -7.7675E-03 | 1.2635E-02 | -2.0405E-03 | 4.6954E-04 |
| 12 | -2.7736 | 1.7242E-02 | 3.0183E-03 | -8.1547E-03 | 3.6294E-03 |
| 13 | -187.17 | -4.6913E-02 | -1.3864E-02 | 2.4192E-03 | -2.1398E-03 |
| 14 | -9.1363 | -3.9966E-02 | 3.8393E-03 | -1.0338E-03 | 8.5276E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.924 | mm | 0.0077 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.558 | mm | 0.0285 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.228 | mm | 0.0738 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.053 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.297 | mm | 0.0184 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.185 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.798 | mm | 0.0304 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated 9.3173), `f_element4` (calculated -2.31987),
  `f_element6` (calculated -3.83187): patent's element focal lengths follow from an index of about
  1.641, not the printed d-line 1.635 (~1% off).
