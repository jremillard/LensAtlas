# Wide-angle lens, 7 elements, 3.08 mm, f/2.31

- lens: US9678312B2/example-6
- source: US9678312B2
- example: Example 6, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.31
- half_field_deg: 68.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 3.08 mm at f/2.31, with a half field of
68.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.8558 | 0.78 | 1.7725 / 49.6 | element 1 |
| 2 | 3.8087 | 3.3814 | air |  |
| 3 | 23.7653 | 1.776 | 1.95906 / 17.47 | element 2 |
| 4 | -21.449 | 0.5499 | air |  |
| 5 | 207.8331 | 2.4023 | 1.755 / 52.32 | element 3 |
| 6 | -7.6782 | 0.15 | air |  |
| 7 | infinity | 0.4657 | air | stop |
| 8 | -6.3146 | 0.8783 | 1.95906 / 17.47 | element 4 |
| 9 | 28.2066 | 0.5677 | air |  |
| 10 | -136.2051 | 2.5977 | 1.8061 / 40.93 | element 5, asphere |
| 11 | -5.2946 | 0.1717 | air | asphere |
| 12 | 7.4569 | 3.65 | 1.618 / 63.33 | element 6 |
| 13 | -8.2615 | 1.716 | air |  |
| 14 | -5.2432 | 0.9001 | 1.95906 / 17.47 | element 7 |
| 15 | -17.1677 | 1.8187 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 1.598928E-03 | -8.9298886E-03 | 8.7157162E-03 | -6.357801E-03 | 1.859176E-03 | -3.2869423E-04 | 3.0763949E-04 |
| 11 | 0 | 8.4588071E-04 | -3.1804614E-03 | 2.8686715E-03 | -1.6330592E-03 | 3.0027135E-04 | 5.50532E-05 | -1.9054416E-05 |

| surface | A10 | A11 |
|---|---|---|
| 10 | -2.0452576E-04 | 3.9003095E-05 |
| 11 | -6.1129327E-06 | 1.6540106E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
