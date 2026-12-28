# Camera lens, 20 elements, 19.174 mm, f/2.81

- lens: US10168513B2/example-4
- source: US10168513B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.174
- f_number: 2.81
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 19.174 mm at f/2.81, with a half field of
38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.43452 | 2.3 | 2.001 / 29.13 | element 1 |
| 2 | 36.6152 | 11.626 | air |  |
| 3 | -158.53008 | 2.199 | 1.89919 / 37.61 | element 2 |
| 4 | 148.94755 | 10.875 | air |  |
| 5 | 70.61573 | 3.941 | 1.73914 / 25.88 | element 3 |
| 6 | 139.97863 | 7.859 | air |  |
| 7 | -555.35725 | 4.379 | 1.58171 / 70.12 | element 4 |
| 8 | -134.48299 | 8.899 | air |  |
| 9 | 104.16586 | 2.199 | 1.82385 / 29 | element 5 |
| 10 | 48.1813 | 13.319 | 1.51971 / 77.73 | element 6 |
| 11 | -78.29202 | 0.12 | air |  |
| 12 | 69.10274 | 3.29 | 1.87983 / 41.07 | element 7 |
| 13 | 126.18802 | 0.669 | air |  |
| 14 | 50.22693 | 4.744 | 1.59263 / 68.65 | element 8 |
| 15 | 224.32942 | 0.284 | air |  |
| 16 | 69.37232 | 1.201 | 1.89999 / 32.83 | element 9 |
| 17 | 21.32743 | 6.021 | air |  |
| 18 | -40.54826 | 1.2 | 1.59283 / 68.62 | element 10 |
| 19 | 52.95905 | 0.119 | air |  |
| 20 | 36.32561 | 4.894 | 1.87368 / 22.97 | element 11 |
| 21 | -55.6343 | 2.132 | air |  |
| 22 | -34.18995 | 2.001 | 1.9 / 37.29 | element 12 |
| 23 | 201.15049 | 29.414 | air |  |
| 24 | 99.24431 | 1.051 | 1.90001 / 37.82 | element 13 |
| 25 | 30.06991 | 5.171 | 1.44157 / 94.18 | element 14 |
| 26 | -100.59908 | 0.151 | air |  |
| 27 | 44.55772 | 2.242 | 1.9 / 36.27 | element 15 |
| 28 | 216.58347 | 16.893 | air |  |
| 29 | infinity | 5.223 | air | stop |
| 30 | 57.13395 | 3.336 | 1.83221 / 44.11 | element 16 |
| 31 | 353.92249 | 9.74 | air |  |
| 32 | 95.97311 | 1.729 | 1.70462 / 34.5 | element 17 |
| 33 | 23.86217 | 7.81 | 1.497 / 81.54 | element 18 |
| 34 | -53.94742 | 9.961 | air |  |
| 35 | 51.91054 | 8.793 | 1.497 / 81.54 | element 19 |
| 36 | -21.62364 | 3.001 | 1.96232 / 31.74 | element 20 |
| 37 | 258.48265 | 0 | air |  |
| 38 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 39 | infinity | 25.968 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.174 | mm | 0.0767 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
