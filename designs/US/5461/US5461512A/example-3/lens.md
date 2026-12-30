# Zoom lens, 7 elements, 20.6 to 58.17 mm, f/4.6 to 7

- lens: US5461512A/example-3
- source: US5461512A
- example: Example 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 58.17
- f_number: 4.6 to 7
- half_field_deg: 39.24 to 16.24
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom camera lens having three moving groups".
It has 7 elements with spherical surfaces only. The focal length is 20.6 to 58.17 mm at f/4.6 to 7,
with a half field of 39.24 to 16.24 degrees. The table gives 3 positions.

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
| 1 | 20.6 | 4.6 | 39.24 | 9.417 | 9.978 | 5.69 |
| 2 | 34.63 | not given | not given | 7.975 | 4.345 | 22.65 |
| 3 | 58.17 | 7 | 16.24 | 6.079 | 1 | 50.54 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.255 | 1 | 1.71616 / 53.8 | element 1 |
| 2 | 9.542 | 3.277 | air |  |
| 3 | 16.31 | 3.205 | 1.57835 / 41.5 | element 2 |
| 4 | -2039.98 | d4 | air |  |
| 5 | infinity | 2.413 | air | stop |
| 6 | -31.115 | 2.092 | 1.48914 / 70.4 | element 3 |
| 7 | -13.06 | 0.2 | air |  |
| 8 | 32.76 | 4.766 | 1.48914 / 70.4 | element 4 |
| 9 | -7.99 | 1 | 1.76167 / 27.6 | element 5 |
| 10 | -13.705 | d10 | air |  |
| 11 | -17.25 | 2.782 | 1.81265 / 25.4 | element 6 |
| 12 | -12.25 | 2.182 | air |  |
| 13 | -11.26 | 1 | 1.71616 / 53.8 | element 7 |
| 14 | 64.01 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.69 | mm | 0.06 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.65 | mm | 0.06 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 58.17 | mm | 0.233 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.54 | mm | 0.06 | printed | Example 3 in text.md |
| fg_1 | focal length of a group | surfaces 1 to 4 alone | -118.06 | mm | 0.23612 | printed | text behind the table of example 3 |
| fg_2 | focal length of a group | surfaces 6 to 10 alone | 17.61 | mm | 0.03522 | printed | text behind the table of example 3 |
| fg_3 | focal length of a group | surfaces 11 to 14 alone | -19.04 | mm | 0.03808 | printed | text behind the table of example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices with three decimals (1.713, 1.755, 1.487, ...) and says that they are
  for the e line. They are the d-line values of known glasses. With them the focal lengths come out
  0.6 to 1 % too long; with the e-line indices of the same glasses all printed focal lengths and
  image distances follow. These e-line values are used here.
- The patent gives the F-number and the field of the two end positions only.
- The table was read by an AI from the text of the patent and traced before it was taken.
