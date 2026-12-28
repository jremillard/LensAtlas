# Wide-angle lens, 7 elements, 2.98 mm, f/1.81

- lens: US9678312B2/example-3
- source: US9678312B2
- example: Example 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 1.81
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 2.98 mm at f/1.81, with a half field of
69 degrees.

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
- Half field: 69.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.7615 | 0.75 | 1.7725 / 49.6 | element 1 |
| 2 | 3.8131 | 3.3532 | air |  |
| 3 | 20.2374 | 1.7159 | 1.95906 / 17.47 | element 2 |
| 4 | -22.9079 | 0.6577 | air |  |
| 5 | 214.5376 | 2.827 | 1.6968 / 55.53 | element 3 |
| 6 | -7.429 | 0.15 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | -6.1283 | 0.85 | 1.95906 / 17.47 | element 4 |
| 9 | 26.5296 | 0.4002 | air |  |
| 10 | -136.1837 | 2.1922 | 1.8061 / 40.93 | element 5, asphere |
| 11 | -5.1997 | 0.11 | air | asphere |
| 12 | 6.1283 | 3.7129 | 1.62299 / 58.16 | element 6 |
| 13 | -7.7491 | 1.331 | air |  |
| 14 | -4.8529 | 0.7 | 1.84666 / 23.78 | element 7 |
| 15 | -22.7951 | 1.006 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | 2.5903985E-03 | -1.0552434E-02 | 9.4244248E-03 | -6.4904879E-03 | 2.0006832E-03 | -3.7284039E-04 | 2.9666995E-04 |
| 11 | 0 | 1.6673551E-03 | -4.6057934E-03 | 4.1186081E-03 | -2.3488634E-03 | 4.1564402E-04 | 1.018021E-04 | -2.9795017E-05 |

| surface | A10 | A11 |
|---|---|---|
| 10 | -2.1270812E-04 | 4.4707931E-05 |
| 11 | -1.2731743E-05 | 3.4597527E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.97 | mm | 0.00788 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
