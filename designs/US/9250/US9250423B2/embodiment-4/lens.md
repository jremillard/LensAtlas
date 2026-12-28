# Zoom lens, 12 elements, 45.4 to 144 mm, f/4.16 to 5.76

- lens: US9250423B2/embodiment-4
- source: US9250423B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45.4 to 144
- f_number: 4.16 to 5.76
- half_field_deg: 13.44 to 4.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 12 elements and 2 aspheric
surfaces. The focal length is 45.4 to 144 mm at f/4.16 to 5.76, with a half field of 13.44 to 4.27
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 45.4004 | 4.16038 | 13.4388 | 6.1809 | 17.406 | 1.5348 | 17.1221 | 0.45 |
| 2 | 80.8563 | 5.2426 | 7.5382 | 21.4764 | 7.6009 | 4.3295 | 16.7857 | 7.7966 |
| 3 | 144.0003 | 5.75634 | 4.2739 | 44.1811 | 0.6869 | 2.3574 | 20.4688 | 12.9996 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.732 | 1.1 | 1.8061 / 33.3 | element 1 |
| 2 | 35.0922 | 4.023 | 1.56384 / 60.8 | element 2 |
| 3 | -333.4923 | d3 | air |  |
| 4 | -158.762 | 0.7 | 1.8061 / 33.3 | element 3 |
| 5 | 16.1697 | 2.2053 | 1.94595 / 18 | element 4 |
| 6 | 49.7377 | 1.1474 | air |  |
| 7 | -58.5099 | 0.7 | 1.72825 / 28.3 | element 5 |
| 8 | 77.0265 | d8 | air |  |
| 9 | 20.7792 | 3.0547 | 1.80998 / 40.9 | element 6 |
| 10 | -114.8753 | 0.6336 | air | asphere |
| 11 | 13.9442 | 3.505 | 1.72916 / 54.7 | element 7 |
| 12 | -116.7351 | 1.4505 | 2.001 / 29.1 | element 8 |
| 13 | 11.2704 | 3.6496 | air |  |
| 14 | infinity | 2.2246 | air | stop |
| 15 | 22.3752 | 2.3917 | 1.5176 / 63.5 | element 9 |
| 16 | -83.7427 | d16 | air | asphere |
| 17 | 39.0639 | 0.6 | 1.7725 / 49.6 | element 10 |
| 18 | 17.2183 | d18 | air |  |
| 19 | -21.5451 | 0.7 | 1.48749 / 70.4 | element 11 |
| 20 | -46.1035 | d20 | air |  |
| 21 | -65.376 | 2.1896 | 1.84666 / 23.8 | element 12 |
| 22 | -27.5587 | 18.9311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.25359E-05 | -8.52468E-09 | -9.66856E-11 | 2.43778E-13 |
| 16 | 0 | 1.30246E-05 | -2.51365E-07 | 9.13729E-09 | -1.07104E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45.4004 | mm | 0.182 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.4388 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 80.8563 | mm | 0.323 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.5382 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 144.0003 | mm | 0.576 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.2739 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
