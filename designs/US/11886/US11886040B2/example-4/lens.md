# Camera lens, 8 elements, 16.5 mm, f/1.03

- lens: US11886040B2/example-4
- source: US11886040B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.5
- f_number: 1.03
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements and 2 aspheric surfaces. The focal length is 16.5 mm at f/1.03, with a half field of 29
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.5892 | 2 | 1.788 / 47.4 | element 1 |
| 2 | 23.85607 | 12.34838 | air |  |
| 3 | 1131.71835 | 3 | 1.5168 / 64.2 | element 2 |
| 4 | 38.16222 | 28.38847 | air |  |
| 5 | 173.87968 | 20 | 1.58313 / 59.4 | element 3 |
| 6 | -53.91883 | 0.5 | air |  |
| 7 | 54.96266 | 13.33122 | 1.755 / 52.3 | element 4 |
| 8 | -187.02181 | 1 | air |  |
| 9 | infinity | 20 | air | stop |
| 10 | -21.10834 | 3 | 1.95906 / 17.5 | element 5 |
| 11 | 68.21153 | 3 | air |  |
| 12 | 181.55923 | 10 | 1.801 / 35 | element 6 |
| 13 | -28.48193 | 0.1 | air |  |
| 14 | 51.01095 | 8 | 1.8061 / 40.9 | element 7, asphere |
| 15 | -38.72697 | 1.71479 | air | asphere |
| 16 | -73.63577 | 2 | 1.95906 / 17.5 | element 8 |
| 17 | -227.70763 | 15 | air |  |
| 18 | infinity | 3.6 | 1.5168 / 64.2 |  |
| 19 | infinity | 3.05424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 14 | 0 | 9.1763838E-06 | -5.0974125E-06 | -7.545051E-08 | 5.0458251E-10 |
| 15 | 0 | 1.7526573E-05 | 2.0947244E-06 | -4.1101912E-08 | 1.2250383E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.5 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 20.43 | mm | 0.0817 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
