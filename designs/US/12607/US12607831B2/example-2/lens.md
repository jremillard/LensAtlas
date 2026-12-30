# Telephoto lens, 5 elements, 30.6 mm, f/4.4

- lens: US12607831B2/example-2
- source: US12607831B2
- example: Example 2, in text.md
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
It has 5 elements and 10 aspheric surfaces. The focal length is 30.6 mm at f/4.4.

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
| 1 | 7.3015 | 1.687 | 1.5349 / 55.7 | element 1, asphere |
| 2 | -393.4619 | 1.005 | air | asphere |
| 3 | 41.8557 | 0.5 | 1.6392 / 23.5 | element 2, asphere |
| 4 | 9.8405 | 0.3 | air | asphere |
| 5 | 8.5057 | 1.2 | 1.6608 / 20.4 | element 3, asphere |
| 6 | -70.5921 | 1.215 | air | asphere |
| 7 | -10.7425 | 0.801 | 1.6392 / 23.5 | element 4, asphere |
| 8 | 5.9211 | 0.294 | air | asphere |
| 9 | 21.3001 | 0.928 | 1.544 / 56 | element 5, asphere |
| 10 | -23.9851 | 1.2 | air | asphere |
| 11 | infinity | 2.756 | 1.7174 / 29.5 | first prism |
| 12 | infinity | 3.898 | 1.7174 / 29.5 | first prism, after a reflection |
| 13 | infinity | 2.756 | 1.7174 / 29.5 | first prism, after a reflection |
| 14 | infinity | 0.1 | air |  |
| 15 | infinity | 2.756 | 1.7174 / 29.5 | second prism |
| 16 | infinity | 5.513 | 1.7174 / 29.5 | second prism, after a reflection |
| 17 | infinity | 3.898 | 1.7174 / 29.5 | second prism, after a reflection |
| 18 | infinity | 3.898 | 1.7174 / 29.5 | second prism, after a reflection |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.22 | 1.5168 / 64.2 | filter |
| 21 | infinity | 0.506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.54878 | 8.4247E-05 | -1.1888E-05 | -6.7029E-07 | 5.0172E-09 | 4.0236E-10 | 1.2333E-11 | -6.3943E-12 |
| 2 | -90 | -1.8073E-04 | -2.4747E-05 | -4.1913E-07 | 8.0892E-08 | 3.075E-09 | -7.0389E-10 | 1.8886E-11 |
| 3 | 0 | -7.052E-06 | -5.541E-07 | -3.1773E-08 | -1.3567E-09 | -2.1706E-10 | 7.1786E-12 | 0 |
| 4 | 0 | 7.4089E-06 | 1.0296E-06 | 5.1428E-08 | 1.7697E-09 | 1.1791E-09 | 1.5771E-10 | 0 |
| 5 | 0 | -2.5307E-06 | -9.8279E-07 | -2.0475E-09 | 7.8844E-09 | -3.41E-10 | -7.8015E-11 | 0 |
| 6 | 0 | 1.0539E-06 | 1.1985E-06 | 8.804E-09 | -7.2924E-09 | -6.8984E-10 | -5.9647E-10 | 0 |
| 7 | 8.4667 | -2.5513E-03 | 3.9118E-04 | 7.8533E-05 | -9.493E-06 | 1.8284E-07 | 0 | 0 |
| 8 | 2.5724 | -4.6557E-03 | -2.5232E-04 | 3.1219E-05 | 3.7953E-05 | -4.5165E-06 | 0 | 0 |
| 9 | 75.958 | 2.1907E-03 | -7.4545E-04 | -5.3803E-05 | 2.6611E-05 | -2.6356E-06 | 6.4315E-08 | -3.4756E-08 |
| 10 | -90 | 1.4565E-03 | 9.8662E-05 | -5.2227E-05 | -4.8275E-06 | 7.554E-07 | -2.5555E-07 | 2.8842E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.6 | mm | 0.122 | printed | lens table of Example 2 in text.md |
| f_e1 | focal length of element 1 |  | 13.3652 | mm | 0.134 | printed | table 3 |
| f_e2 | focal length of element 2 |  | -20.0519 | mm | 0.201 | printed | table 3 |
| f_e3 | focal length of element 3 |  | 11.4277 | mm | 0.114 | printed | table 3 |
| f_e4 | focal length of element 4 |  | -5.8036 | mm | 0.058 | printed | table 3 |
| f_e5 | focal length of element 5 |  | 20.8002 | mm | 0.208 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two prisms are unfolded, as in the table: the distances add up along the light path.
- The text gives 5.57 mm for the diagonal of the image (IMG HT), and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
