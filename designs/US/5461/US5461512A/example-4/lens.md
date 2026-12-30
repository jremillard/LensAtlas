# Zoom lens, 8 elements, 30.62 to 86.53 mm, f/4.1 to 8.2

- lens: US5461512A/example-4
- source: US5461512A
- example: Example 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.62 to 86.53
- f_number: 4.1 to 8.2
- half_field_deg: 38.84 to 15.55
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom camera lens having three moving groups".
It has 8 elements with spherical surfaces only. The focal length is 30.62 to 86.53 mm at f/4.1 to
8.2, with a half field of 38.84 to 15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The table prints rounded d-line indices; the e-line values (546.1 nm) of the same glasses are
  used, see the notes. The Abbe numbers are the printed ones (d line).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 30.62 | 4.1 | 38.84 | 12.5 | 14.805 | 11.67 |
| 2 | 51.48 | not given | not given | 9.901 | 6.375 | 39.93 |
| 3 | 86.53 | 8.2 | 15.55 | 7.12 | 1.328 | 86.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.5789 | 1.5 | 1.71616 / 53.8 | element 1 |
| 2 | 15.3923 | 8.338 | air |  |
| 3 | 41.6405 | 4 | 1.76167 / 27.6 | element 2 |
| 4 | -321.578 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 107.407 | 6.454 | 1.58566 / 46.5 | element 3 |
| 7 | -15.3498 | 0.364 | air |  |
| 8 | -14.2795 | 1.2 | 1.75458 / 35 | element 4 |
| 9 | 24.8353 | 6.037 | 1.51872 / 64.2 | element 5 |
| 10 | -16.4388 | 0.833 | air |  |
| 11 | 45.1331 | 5.019 | 1.48914 / 70.4 | element 6 |
| 12 | -45.133 | d12 | air |  |
| 13 | -33.2522 | 4.796 | 1.76167 / 27.6 | element 7 |
| 14 | -20.416 | 3.102 | air |  |
| 15 | -18.1258 | 1.5 | 1.71616 / 53.8 | element 8 |
| 16 | 74.5288 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.62 | mm | 0.122 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 11.67 | mm | 0.12 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 51.48 | mm | 0.206 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 39.93 | mm | 0.12 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 86.53 | mm | 0.346 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 86.7 | mm | 0.12 | printed | Example 4 in text.md |
| fg_1 | focal length of a group | surfaces 1 to 4 alone | -164.09 | mm | 0.32818 | printed | text behind the table of example 4 |
| fg_2 | focal length of a group | surfaces 6 to 12 alone | 27.29 | mm | 0.05458 | printed | text behind the table of example 4 |
| fg_3 | focal length of a group | surfaces 13 to 16 alone | -30.21 | mm | 0.06042 | printed | text behind the table of example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices with three decimals (1.713, 1.755, 1.487, ...) and says that they are
  for the e line. They are the d-line values of known glasses. With them the focal lengths come out
  0.6 to 1 % too long; with the e-line indices of the same glasses all printed focal lengths and
  image distances follow. These e-line values are used here.
- The patent gives the F-number and the field of the two end positions only.
- The table was read by an AI from the text of the patent and traced before it was taken.
