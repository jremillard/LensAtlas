# Zoom lens, 7 elements, 3.342 to 15.576 mm, f/3.16 to 7.18

- lens: US9274326B2/embodiment-6
- source: US9274326B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.342 to 15.576
- f_number: 3.16 to 7.18
- half_field_deg: 65.09 to 14.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 7 elements and 8 aspheric surfaces. The focal length is
3.342 to 15.576 mm at f/3.16 to 7.18, with a half field of 65.09 to 14.18 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.3418 | 3.1557 | 65.0872 | 12.4104 | 4.8766 | 1 | 0.517025 |
| 2 | 7.2098 | 4.42121 | 29.909 | 4.2618 | 5.1148 | 4.0999 | 0.550076 |
| 3 | 15.5763 | 7.17692 | 14.183 | 0.5 | 5.3871 | 11.0837 | 0.518387 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.0744 | 0.3 | 1.7725 / 49.6 | element 1 |
| 2 | 6.5152 | 4.0062 | air |  |
| 3 | 585.7459 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 8.0965 | 0.7769 | air | asphere |
| 5 | 6.4848 | 1.286 | 2.102 / 16.8 | element 3, asphere |
| 6 | 8.711 | d6 | air | asphere |
| 7 | infinity | -0.2 | air | stop |
| 8 | 3.3386 | 1.4364 | 1.59282 / 68.6 | element 4 |
| 9 | -20.1759 | 0.4 | 2.00272 / 19.3 | element 5 |
| 10 | 51.0496 | 0.7853 | air |  |
| 11 | -5.3363 | 0.6 | 1.52996 / 55.8 | element 6, asphere |
| 12 | -4.6451 | d12 | air | asphere |
| 13 | -5.7209 | 0.8 | 1.52996 / 55.8 | element 7, asphere |
| 14 | -9.6403 | d14 | air | asphere |
| 15 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.60374E-04 | 9.13481E-05 | -3.04337E-06 | 3.20084E-08 | 0 | 0 | 0 |
| 4 | 0 | -1.68637E-03 | 3.01662E-04 | -1.17333E-05 | 1.54893E-07 | 0 | 0 | 0 |
| 5 | 0 | -1.80145E-03 | 2.42995E-04 | -1.73219E-05 | 7.81719E-07 | -3.98036E-08 | 1.39848E-09 | -1.8624E-11 |
| 6 | 0 | -1.2786E-03 | 1.66886E-04 | -1.32463E-05 | 3.46614E-07 | -2.02568E-09 | 0 | 0 |
| 11 | 0 | -4.67985E-03 | 3.65903E-03 | -2.24944E-04 | 3.51473E-05 | 9.47513E-07 | 0 | 0 |
| 12 | 0 | 3.28257E-03 | 3.43065E-03 | -8.45437E-05 | 5.59021E-05 | 0 | 0 | 0 |
| 13 | 0 | 1.93926E-03 | -3.03323E-04 | 1.72439E-05 | -2.97228E-07 | 0 | 0 | 0 |
| 14 | 0 | 1.34194E-03 | -2.00903E-04 | 3.99287E-06 | 2.59728E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3418 | mm | 0.0134 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51691 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 65.0872 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 7.2098 | mm | 0.0288 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.54984 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.909 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 15.5763 | mm | 0.0623 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.51778 | mm | 0.00779 | printed | TABLE-US-00016 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.183 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
