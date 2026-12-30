# Zoom lens, 7 elements, 30.63 to 86.6 mm, f/4.1 to 8.2

- lens: US5461512A/example-2
- source: US5461512A
- example: Example 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.63 to 86.6
- f_number: 4.1 to 8.2
- half_field_deg: 38.84 to 15.15
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom camera lens having three moving groups".
It has 7 elements with spherical surfaces only. The focal length is 30.63 to 86.6 mm at f/4.1 to
8.2, with a half field of 38.84 to 15.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 30.63 | 4.1 | 38.84 | 14.109 | 13.408 | 10.9 |
| 2 | 51.5 | not given | not given | 10.929 | 5.876 | 36.1 |
| 3 | 86.6 | 8.2 | 15.15 | 7.596 | 1.402 | 76.37 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.0035 | 1.5 | 1.71616 / 53.8 | element 1 |
| 2 | 13.0257 | 8.023 | air |  |
| 3 | 23.896 | 4 | 1.76167 / 27.6 | element 2 |
| 4 | 34.2671 | d4 | air |  |
| 5 | infinity | 3.045 | air | stop |
| 6 | 53.129 | 4.039 | 1.48914 / 70.4 | element 3 |
| 7 | -24.6319 | 0.28 | air |  |
| 8 | 373.842 | 7 | 1.48914 / 70.4 | element 4 |
| 9 | -11.3452 | 1.2 | 1.76167 / 27.6 | element 5 |
| 10 | -20.1044 | d10 | air |  |
| 11 | -27.4405 | 4.899 | 1.76167 / 27.6 | element 6 |
| 12 | -17.3869 | 3.428 | air |  |
| 13 | -15.0024 | 1.5 | 1.71616 / 53.8 | element 7 |
| 14 | 132.817 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.63 | mm | 0.123 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.9 | mm | 0.06 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 51.5 | mm | 0.206 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 36.1 | mm | 0.06 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 76.37 | mm | 0.06 | printed | Example 2 in text.md |
| fg_1 | focal length of a group | surfaces 1 to 4 alone | -70.97 | mm | 0.14194 | printed | text behind the table of example 2 |
| fg_2 | focal length of a group | surfaces 6 to 10 alone | 24.37 | mm | 0.04874 | printed | text behind the table of example 2 |
| fg_3 | focal length of a group | surfaces 11 to 14 alone | -29.07 | mm | 0.05814 | printed | text behind the table of example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices with three decimals (1.713, 1.755, 1.487, ...) and says that they are
  for the e line. They are the d-line values of known glasses. With them the focal lengths come out
  0.6 to 1 % too long; with the e-line indices of the same glasses all printed focal lengths and
  image distances follow. These e-line values are used here.
- The patent gives the F-number and the field of the two end positions only.
- The table was read by an AI from the text of the patent and traced before it was taken.
