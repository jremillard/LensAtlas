# Telephoto lens, 13 elements, 145.68 mm, f/8.25

- lens: US12601898B2/example-6
- source: US12601898B2
- example: Example 6, TABLE-US-00017 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 145.68
- f_number: 8.25
- half_field_deg: 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements with spherical surfaces only. The focal length is 145.68 mm at f/8.25, with a half
field of 10.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.6674 | 1.512 | 1.91082 / 35.25 | element 1 |
| 2 | 125.3378 | 0.1004 | air |  |
| 3 | 19.9202 | 3.7965 | 1.497 / 81.54 | element 2 |
| 4 | 149.677 | 1.198 | air |  |
| 5 | -53.9042 | 1.5005 | 1.713 / 53.83 | element 3 |
| 6 | 69.3397 | 2.5628 | 1.53172 / 48.85 | element 4 |
| 7 | -41.9773 | 0.1005 | air |  |
| 8 | 40.1036 | 1.5005 | 1.91082 / 35.25 | element 5 |
| 9 | 13.5963 | 3.2522 | 1.497 / 81.54 | element 6 |
| 10 | 139.0641 | 1.5 | air |  |
| 11 | infinity | 2.1894 | air | stop |
| 12 | 32.4925 | 4.7497 | 1.61309 / 60.61 | element 7 |
| 13 | 20.5761 | 9.2795 | air |  |
| 14 | -87.976 | 2.2027 | 1.8061 / 33.27 | element 8 |
| 15 | -10.0417 | 1.5003 | 1.816 / 46.55 | element 9 |
| 16 | 29.5183 | 1.8977 | air |  |
| 17 | 25.3837 | 3.8321 | 1.59551 / 39.23 | element 10 |
| 18 | -16.6772 | 1.5001 | 1.6968 / 56.2 | element 11 |
| 19 | 44.0247 | 7.565 | air |  |
| 20 | 48.0163 | 5.0804 | 1.64769 / 33.84 | element 12 |
| 21 | -43.8702 | 3.9767 | air |  |
| 22 | -29.9832 | 1.4005 | 1.94595 / 17.98 | element 13 |
| 23 | -73.7262 | 34.1033 | air |  |
| 24 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 25 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 145.68 | mm | 0.583 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.4 deg | 27.35 | mm | 0.547 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
