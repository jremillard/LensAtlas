# Zoom lens, 7 elements, 30.63 to 86.59 mm, f/4.1 to 8.67

- lens: US5461512A/example-6
- source: US5461512A
- example: Example 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.63 to 86.59
- f_number: 4.1 to 8.67
- half_field_deg: 38.61 to 15.22
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom camera lens having three moving groups".
It has 7 elements with spherical surfaces only. The focal length is 30.63 to 86.59 mm at f/4.1 to
8.67, with a half field of 38.61 to 15.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The table prints rounded d-line indices; the e-line values (546.1 nm) of the same glasses are
  used, see the notes. The Abbe numbers are the printed ones (d line).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 30.63 | 4.1 | 38.61 | 60.013 | 10.17 | 10.16 |
| 2 | 51.49 | not given | not given | 26.042 | 2.333 | 30.24 |
| 3 | 86.59 | 8.67 | 15.22 | 1.439 | 1.11 | 50.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -460.06 | 3 | 1.51872 / 64.2 | element 1 |
| 2 | 45.093 | d2 | air |  |
| 3 | 50.887 | 14.42 | 1.71616 / 53.8 | element 2 |
| 4 | -206.036 | 4.477 | air |  |
| 5 | 19.6276 | 8.159 | 1.51872 / 64.2 | element 3 |
| 6 | 55.977 | 4.294 | air |  |
| 7 | -48.5177 | 2.4 | 1.76167 / 27.6 | element 4 |
| 8 | 20.3558 | 1.923 | air |  |
| 9 | 29.1091 | 3.596 | 1.62286 / 60.3 | element 5 |
| 10 | -29.1091 | 2.551 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -48.007 | 3.982 | 1.76167 / 27.6 | element 6 |
| 13 | -19.1574 | 1.605 | air |  |
| 14 | -15.7039 | 3 | 1.71616 / 53.8 | element 7 |
| 15 | -67.5502 | d15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.63 | mm | 0.123 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.16 | mm | 0.06 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 51.49 | mm | 0.206 | printed | Example 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.24 | mm | 0.06 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 86.59 | mm | 0.346 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.2 | mm | 0.06 | printed | Example 6 in text.md |
| fg_1 | focal length of a group | surfaces 1 to 2 alone | -79.01 | mm | 0.31604 | printed | text behind the table of example 6 |
| fg_2 | focal length of a group | surfaces 3 to 10 alone | 38.07 | mm | 0.15228 | printed | text behind the table of example 6 |
| fg_3 | focal length of a group | surfaces 12 to 15 alone | -109 | mm | 0.436 | printed | text behind the table of example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the indices with three decimals (1.713, 1.755, 1.487, ...) and says that they are
  for the e line. They are the d-line values of known glasses. With them the focal lengths come out
  0.6 to 1 % too long; with the e-line indices of the same glasses all printed focal lengths and
  image distances follow. These e-line values are used here.
- Spacing B of the middle position is printed as 3.982, the thickness of lens 6. Used here: 2.333,
  from the printed lens length (81.782); with it the focal length is 51.49 and the image distance
  30.24, both as printed.
- The patent gives the F-number and the field of the two end positions only.
- The table was read by an AI from the text of the patent and traced before it was taken.
