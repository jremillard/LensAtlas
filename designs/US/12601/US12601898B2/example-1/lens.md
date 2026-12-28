# Telephoto lens, 14 elements, 145.65 mm, f/8.26

- lens: US12601898B2/example-1
- source: US12601898B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 145.65
- f_number: 8.26
- half_field_deg: 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 14 elements with spherical surfaces only. The focal length is 145.65 mm at f/8.26, with a half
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
| 1 | 53.8153 | 1.5078 | 1.91082 / 35.25 | element 1 |
| 2 | 125.3214 | 0.1001 | air |  |
| 3 | 20.1525 | 3.7877 | 1.497 / 81.54 | element 2 |
| 4 | 162.8269 | 1.2378 | air |  |
| 5 | -54.5472 | 1.5003 | 1.6968 / 56.2 | element 3 |
| 6 | 68.0984 | 2.4123 | 1.53172 / 48.85 | element 4 |
| 7 | -43.3719 | 0.1002 | air |  |
| 8 | 40.6255 | 1.5002 | 1.91082 / 35.25 | element 5 |
| 9 | 13.3958 | 3.2905 | 1.497 / 81.54 | element 6 |
| 10 | 133.826 | 1.5005 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 31.9091 | 5.008 | 1.6172 / 53.93 | element 7 |
| 13 | -153.7992 | 0.9999 | 1.6595 / 57.38 | element 8 |
| 14 | 20.5896 | 10.1295 | air |  |
| 15 | -93.2866 | 2.0094 | 1.85026 / 32.3 | element 9 |
| 16 | -11.1108 | 1.5099 | 1.816 / 46.55 | element 10 |
| 17 | 26.5955 | 1.6893 | air |  |
| 18 | 24.7869 | 3.823 | 1.57501 / 41.51 | element 11 |
| 19 | -16.246 | 1.5 | 1.6968 / 56.2 | element 12 |
| 20 | 53.7465 | 7.0453 | air |  |
| 21 | 49.211 | 4.8109 | 1.6398 / 34.47 | element 13 |
| 22 | -45.0978 | 3.9381 | air |  |
| 23 | -28.7098 | 1.4003 | 1.94595 / 17.98 | element 14 |
| 24 | -60.3284 | 33.9881 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 145.65 | mm | 0.583 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.4 deg | 27.35 | mm | 0.547 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
