# Telephoto lens, 13 elements, 130.957 mm, f/1.85

- lens: US11899278B2/example-4
- source: US11899278B2
- example: Numerical Example 4, TABLE-US-00016 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 130.957
- f_number: 1.85
- half_field_deg: 9.38
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Sony Group Corporation from the patent "Imaging lens and imaging apparatus". It
has 13 elements and one aspheric surface. The focal length is 130.957 mm at f/1.85, with a half
field of 9.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.4472 | 5.8805 | 1.61997 / 63.88 | element 1 |
| 2 | 182.0945 | 0.4 | air |  |
| 3 | 47.0377 | 11.5 | 1.437 / 95.1 | element 2 |
| 4 | 97.0443 | 2.0873 | air |  |
| 5 | 55.6824 | 2.8955 | 2.001 / 29.13 | element 3 |
| 6 | 37.2222 | 0.9793 | air |  |
| 7 | 39.2118 | 11.5 | 1.55032 / 75.5 | element 4 |
| 8 | 143.303 | 1.7386 | air |  |
| 9 | 72.9931 | 5.6237 | 1.58313 / 59.38 | element 5, asphere |
| 10 | 196.3695 | 3 | air |  |
| 11 | 122.903 | 3.0582 | 1.95906 / 17.47 | element 6 |
| 12 | 442.0137 | 1.9 | 1.8042 / 46.5 | element 7 |
| 13 | 37.1784 | 4.6215 | air |  |
| 14 | 131.0165 | 1.6 | 1.72916 / 54.67 | element 8 |
| 15 | 60.4066 | 18.1666 | air |  |
| 16 | infinity | 12.4024 | air | stop |
| 17 | 80.3111 | 1.25 | 1.74077 / 27.76 | element 9 |
| 18 | 42.3231 | 5.5 | 1.61997 / 63.88 | element 10 |
| 19 | -87.2511 | 11.8342 | air |  |
| 20 | 253.3744 | 9.7391 | 1.8061 / 33.27 | element 11 |
| 21 | -64.8939 | 1.29 | 1.51742 / 52.15 | element 12 |
| 22 | 76.3988 | 5 | air |  |
| 23 | -65.7371 | 1.28 | 1.7433 / 49.22 | element 13 |
| 24 | -473.4994 | 18.0724 | air |  |
| 25 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -1.244522E-06 | -3.451236E-10 | -5.801672E-14 | 9.08222E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 130.957 | mm | 0.524 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.38 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
