# Telephoto lens, 5 elements, 30.6 mm, f/4.4

- lens: US12607831B2/example-1
- source: US12607831B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.6
- f_number: 4.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Samsung Electro-Mechanics from a patent on folded lens systems for telephones.
It has 5 elements and 6 aspheric surfaces. The focal length is 30.6 mm at f/4.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.785.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1309 | 1.787 | 1.5349 / 55.7 | element 1, asphere |
| 2 | -134.8793 | 1 | air | asphere |
| 3 | 36.1134 | 0.7 | 1.6392 / 23.5 | element 2 |
| 4 | 9.1403 | 0.3 | air |  |
| 5 | 8.1143 | 1.161 | 1.6608 / 20.4 | element 3 |
| 6 | -161.9693 | 1.1 | air |  |
| 7 | -11.0678 | 0.8 | 1.6392 / 23.5 | element 4, asphere |
| 8 | 6.0059 | 0.285 | air | asphere |
| 9 | 19.2464 | 1 | 1.544 / 56 | element 5, asphere |
| 10 | -44.1533 | 0.5 | air | asphere |
| 11 | infinity | 3.898 | 1.7174 / 29.5 | first prism |
| 12 | infinity | 3.898 | 1.7174 / 29.5 | first prism, after a reflection |
| 13 | infinity | 5.513 | 1.7174 / 29.5 | first prism, after a reflection |
| 14 | infinity | 2.756 | 1.7174 / 29.5 | first prism, after a reflection |
| 15 | infinity | 0.1 | air |  |
| 16 | infinity | 2.756 | 1.7174 / 29.5 | second prism |
| 17 | infinity | 3.898 | 1.7174 / 29.5 | second prism, after a reflection |
| 18 | infinity | 2.756 | 1.7174 / 29.5 | second prism, after a reflection |
| 19 | infinity | 0.7 | air |  |
| 20 | infinity | 0.22 | 1.5168 / 64.2 | filter |
| 21 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.49362 | 1.1891E-04 | -1.7017E-05 | -4.9315E-07 | 1.5571E-08 | 2.7853E-10 | -3.3011E-11 | -8.7682E-12 |
| 2 | -90 | -1.6709E-04 | -2.3448E-05 | -5.6369E-07 | 8.1767E-08 | 3.6361E-09 | -6.9569E-10 | 1.2786E-11 |
| 7 | 9.1158 | -2.7043E-03 | 3.8128E-04 | 7.9979E-05 | -9.9135E-06 | 2.3333E-07 | 0 | 0 |
| 8 | 2.4552 | -4.7337E-03 | -2.8092E-04 | 1.1412E-05 | 3.9873E-05 | -3.9568E-06 | 0 | 0 |
| 9 | 59.018 | 1.6031E-03 | -8.2411E-04 | -3.2407E-05 | 2.6456E-05 | -3.2015E-06 | 4.1698E-08 | 9.7504E-09 |
| 10 | -90 | 1.5605E-03 | 2.7941E-04 | -7.3063E-05 | -6.6544E-06 | 1.1291E-06 | -1.6256E-07 | 2.2781E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.6 | mm | 0.122 | printed | lens table of Example 1 in text.md |
| f_e1 | focal length of element 1 |  | 12.6648 | mm | 0.127 | printed | table 1 |
| f_e2 | focal length of element 2 |  | -19.1519 | mm | 0.192 | printed | table 1 |
| f_e3 | focal length of element 3 |  | 11.5936 | mm | 0.116 | printed | table 1 |
| f_e4 | focal length of element 4 |  | -5.9221 | mm | 0.059 | printed | table 1 |
| f_e5 | focal length of element 5 |  | 24.6716 | mm | 0.247 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Table 2 is shifted for surfaces 1 and 10:** the row of the conic constant holds their radii
  (7.1309 and -44.153), the next row the conic constant, and so on. The terms are entered one row
  up. Then the image is sharp and the numbers are like those of the second example.
- The two prisms are unfolded, as in the table: the distances add up along the light path.
- The text gives 5.57 mm for the diagonal of the image (IMG HT), and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
