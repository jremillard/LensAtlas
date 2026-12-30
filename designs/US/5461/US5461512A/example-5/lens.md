# Zoom lens, 7 elements, 25.75 to 72.76 mm, f/4.6 to 7

- lens: US5461512A/example-5
- source: US5461512A
- example: Example 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.75 to 72.76
- f_number: 4.6 to 7
- half_field_deg: 39.77 to 16.45
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom camera lens having three moving groups".
It has 7 elements with spherical surfaces only. The focal length is 25.75 to 72.76 mm at f/4.6 to 7,
with a half field of 39.77 to 16.45 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 25.75 | 4.6 | 39.77 | 14.774 | 9.393 | 11.347 | 7.04 |
| 2 | 43.27 | not given | not given | 10.511 | 9.55 | 5.519 | 25.22 |
| 3 | 72.76 | 7 | 16.45 | 8.606 | 7.473 | 1.099 | 57.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.2283 | 1.3 | 1.71616 / 53.8 | element 1 |
| 2 | 13.7289 | d2 | air |  |
| 3 | 22.5046 | 2.884 | 1.57835 / 41.5 | element 2 |
| 4 | 127.293 | d4 | air |  |
| 5 | infinity | 4.548 | air | stop |
| 6 | -39.3727 | 2.342 | 1.48914 / 70.4 | element 3 |
| 7 | -20.0532 | 0.2 | air |  |
| 8 | 37.8954 | 5.721 | 1.48914 / 70.4 | element 4 |
| 9 | -10.5998 | 1 | 1.76167 / 27.6 | element 5 |
| 10 | -20.0815 | d10 | air |  |
| 11 | -22.7888 | 4.513 | 1.81265 / 25.4 | element 6 |
| 12 | -16.1794 | 4.079 | air |  |
| 13 | -14.4274 | 1.3 | 1.71616 / 53.8 | element 7 |
| 14 | 115.109 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.75 | mm | 0.103 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.04 | mm | 0.06 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 43.27 | mm | 0.173 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.22 | mm | 0.06 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 72.76 | mm | 0.291 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.12 | mm | 0.06 | printed | Example 5 in text.md |
| fg_1 | focal length of a group | surfaces 1 to 2 alone | -38.77 | mm | 0.07754 | printed | text behind the table of example 5 |
| fg_2 | focal length of a group | surfaces 3 to 4 alone | 46.8 | mm | 0.0936 | printed | text behind the table of example 5 |
| fg_3 | focal length of a group | surfaces 6 to 10 alone | 27.21 | mm | 0.05442 | printed | text behind the table of example 5 |
| fg_4 | focal length of a group | surfaces 11 to 14 alone | -26.59 | mm | 0.05318 | printed | text behind the table of example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices with three decimals (1.713, 1.755, 1.487, ...) and says that they are
  for the e line. They are the d-line values of known glasses. With them the focal lengths come out
  0.6 to 1 % too long; with the e-line indices of the same glasses all printed focal lengths and
  image distances follow. These e-line values are used here.
- The patent gives the F-number and the field of the two end positions only.
- The table was read by an AI from the text of the patent and traced before it was taken.
