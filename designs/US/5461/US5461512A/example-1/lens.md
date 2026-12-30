# Zoom lens, 7 elements, 25.75 to 72.81 mm, f/4.6 to 7

- lens: US5461512A/example-1
- source: US5461512A
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.75 to 72.81
- f_number: 4.6 to 7
- half_field_deg: 40.03 to 16.55
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom camera lens having three moving groups".
It has 7 elements with spherical surfaces only. The focal length is 25.75 to 72.81 mm at f/4.6 to 7,
with a half field of 40.03 to 16.55 degrees. The table gives 3 positions.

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
| 1 | 25.75 | 4.6 | 40.03 | 12.647 | 12.503 | 7.97 |
| 2 | 43.31 | not given | not given | 10.403 | 5.318 | 30.2 |
| 3 | 72.81 | 7 | 16.55 | 7.598 | 1.08 | 66.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.8205 | 1.3 | 1.71616 / 53.8 | element 1 |
| 2 | 11.9916 | 7.8 | air |  |
| 3 | 34.9306 | 3.4 | 1.76167 / 27.6 | element 2 |
| 4 | 90.1422 | d4 | air |  |
| 5 | infinity | 1.641 | air | stop |
| 6 | 79.3527 | 5.735 | 1.48914 / 70.4 | element 3 |
| 7 | -20.3517 | 0.25 | air |  |
| 8 | 253.018 | 5.682 | 1.48914 / 70.4 | element 4 |
| 9 | -10.1265 | 1 | 1.76167 / 27.6 | element 5 |
| 10 | -17.6583 | d10 | air |  |
| 11 | -23.6888 | 4.666 | 1.76167 / 27.6 | element 6 |
| 12 | -15.5713 | 2.957 | air |  |
| 13 | -13.8594 | 1.3 | 1.71616 / 53.8 | element 7 |
| 14 | 102.021 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.75 | mm | 0.103 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.97 | mm | 0.06 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 43.31 | mm | 0.173 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.2 | mm | 0.06 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 72.81 | mm | 0.291 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 66.05 | mm | 0.06 | printed | Example 1 in text.md |
| fg_1 | focal length of a group | surfaces 1 to 4 alone | -81.08 | mm | 0.16216 | printed | text behind the table of example 1 |
| fg_2 | focal length of a group | surfaces 6 to 10 alone | 22.19 | mm | 0.04438 | printed | text behind the table of example 1 |
| fg_3 | focal length of a group | surfaces 11 to 14 alone | -25.44 | mm | 0.05088 | printed | text behind the table of example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices with three decimals (1.713, 1.755, 1.487, ...) and says that they are
  for the e line. They are the d-line values of known glasses. With them the focal lengths come out
  0.6 to 1 % too long; with the e-line indices of the same glasses all printed focal lengths and
  image distances follow. These e-line values are used here.
- r12 is printed as 13.8594 in the table and as -13.8594 in claim 8. Used here: -13.8594.
- The patent gives the F-number and the field of the two end positions only.
- The table was read by an AI from the text of the patent and traced before it was taken.
