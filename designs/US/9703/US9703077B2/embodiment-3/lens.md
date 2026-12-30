# Wide-angle lens, 5 elements, 2.9 mm, f/2.2

- lens: US9703077B2/embodiment-3
- source: US9703077B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 5 elements and 7 aspheric surfaces. The focal length is 2.9 mm at f/2.2,
with a half field of 70 degrees.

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
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -461.325 | 1.168874 | 1.622769 / 63.4774 | element 1 |
| 2 | 4.73832 | 11.7509 | air |  |
| 3 | 6.48606 | 1.392589 | 1.565 / 58 | element 2, asphere |
| 4 | -7.32845 | 0 | air | asphere |
| 5 | infinity | 2.862129 | air | stop |
| 6 | -7.36883 | 1.229507 | 1.644774 / 21.6279 | element 3, asphere |
| 7 | 5.02923 | 0.274878 | air | asphere |
| 8 | 8.73381 | 3.467115 | 1.552112 / 57.7131 | element 4, asphere |
| 9 | -2.98445 | 0.05 | air | asphere |
| 10 | 22.51061 | 1.191578 | 1.565 / 58 | element 5, asphere |
| 11 | 93.14021 | 0.5 | air |  |
| 12 | infinity | 0.7 | 1.517 / 64.13 |  |
| 13 | infinity | 2.615702 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.139477 | -8.56365E-04 | 6.95466E-06 | 1.92675E-07 | -3.99809E-08 |
| 4 | -1.978028 | 0.00110979 | -4.75809E-06 | 1.1131E-06 | -9.16243E-07 |
| 6 | -12.511312 | -0.00276312 | 4.99809E-04 | -9.45992E-05 | 8.93289E-06 |
| 7 | 1.437916 | -0.0136797 | 1.77065E-04 | 2.49097E-04 | -3.63432E-05 |
| 8 | -0.22425 | -0.0132437 | 5.77848E-04 | 3.3831E-05 | -4.12721E-06 |
| 9 | -1.105682 | -7.34351E-04 | -6.7579E-04 | 9.35561E-05 | -4.62981E-06 |
| 10 | -0.666697 | -0.00351652 | -1.12313E-04 | 1.27819E-05 | -7.18537E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89959 | mm | 0.0116 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.5239 | mm | 0.0602 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.31991 | mm | 0.0506 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.46251 | mm | 0.0357 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.50274 | mm | 0.036 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 52.222 | mm | 0.418 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 70 deg | 3.25 | mm | 0.065 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `ih` (calculated 2.92998): printed HOI is 3.25 (27.1876/8.36542), the chief ray
  at 70 degrees lands at 2.93; the inflection point HIF411 is also not reproduced, so the
  coefficient table is probably not exactly that of this design.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant. A4
  of surface 10: the patent prints 0.00351652. With that number rays don't focus. With the opposite
  sign they do, so the printed number is a misprint and -0.00351652 is used.
