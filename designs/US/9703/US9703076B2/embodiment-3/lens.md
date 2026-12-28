# Wide-angle lens, 5 elements, 1.888 mm, f/2.4

- lens: US9703076B2/embodiment-3
- source: US9703076B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.888
- f_number: 2.4
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 6 aspheric surfaces. The focal length is 1.888 mm at f/2.4,
with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.91929 | 8 | 1.6935 / 53.2008 | element 1 |
| 2 | 8.93712 | 4.534054 | air |  |
| 3 | -10.9314 | 2.589981 | 1.565 / 58 | element 2, asphere |
| 4 | 4.1986 | 1.90945 | air | asphere |
| 5 | 8.94698 | 15.09451 | 1.65 / 21.4 | element 3, asphere |
| 6 | 6.88751 | 0.201138 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 5.44657 | 0.862168 | 1.516798 / 64.1983 | element 4 |
| 9 | -8.20618 | 0.05 | air |  |
| 10 | 5.40478 | 7.623778 | 1.565 / 58 | element 5, asphere |
| 11 | -16.3661 | 0.5 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 1.681977 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -33.842328 | 1.43925E-04 | -2.85464E-07 | -6.9303E-08 | -8.85926E-10 | 4.42588E-11 | -3.43828E-13 |
| 4 | -0.315478 | 1.1474E-03 | -5.72737E-07 | 3.0567E-06 | -3.27619E-08 | -1.1052E-08 | -1.0768E-10 |
| 5 | -10.519855 | 1.1288E-03 | 3.59028E-05 | -1.51872E-07 | -3.89178E-07 | 4.04119E-08 | -1.25684E-09 |
| 6 | -3.827857 | 1.87353E-03 | -2.66821E-04 | 1.3031E-04 | -2.79158E-05 | 3.59518E-07 | -3.11858E-10 |
| 10 | -6.429362 | 4.28284E-03 | -4.51504E-04 | 4.19721E-05 | -4.57813E-06 | 2.9148E-08 | -6.4868E-10 |
| 11 | -33.686156 | 5.2407E-03 | 8.96886E-05 | 2.69984E-05 | 3.20948E-06 | -3.29288E-09 | 1.51926E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88752 | mm | 0.00755 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -16.2771 | mm | 0.13 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.04004 | mm | 0.0403 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.0026 | mm | 0.192 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.45581 | mm | 0.0516 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.2084 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 24.3909): patent's element focal lengths are for its
  555 nm reference wavelength, indices are d-line.
