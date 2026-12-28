# Wide-angle lens, 10 elements, 10.304 mm, f/2.89

- lens: US12443007B2/example-6
- source: US12443007B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.304
- f_number: 2.89
- half_field_deg: 56.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 10.304 mm at f/2.89, with a half field
of 56.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.72601 | 1 | 1.883 / 39.22 | element 1 |
| 2 | 13.15784 | 4.358 | air |  |
| 3 | 20.75317 | 2 | 1.5642 / 60.41 | element 2, asphere |
| 4 | 10.83497 | 3.712 | air | asphere |
| 5 | 9.7955 | 1 | 1.584 / 56.85 | element 3 |
| 6 | 7.25403 | 7.627 | air |  |
| 7 | -14.354 | 1 | 1.6891 / 31.17 | element 4, asphere |
| 8 | -18.46865 | 1.5 | air | asphere |
| 9 | 94.34955 | 1 | 1.8507 / 26.91 | element 5 |
| 10 | -33.62005 | 0.977 | air |  |
| 11 | infinity | 9.14 | air | stop |
| 12 | 21.80773 | 2 | 1.8349 / 42.69 | element 6 |
| 13 | 10.92491 | 3.324 | 1.68376 / 37.64 | element 7 |
| 14 | 21.79785 | 0.1 | air |  |
| 15 | 16.0649 | 4.178 | 1.48563 / 85.19 | element 8, asphere |
| 16 | -21.18043 | 0.1 | air | asphere |
| 17 | 38.47294 | 3.604 | 1.963 / 24.11 | element 9 |
| 18 | 11.07592 | 5.521 | 1.52841 / 76.45 | element 10 |
| 19 | -33.21732 | 16.148 | air |  |
| 20 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.105 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 4.0008505E-04 | -1.9291343E-05 | -1.3418718E-06 | 8.1295202E-08 | 7.9751103E-09 | -5.2044019E-11 | -4.2237172E-11 |
| 4 | 0 | 3.7846833E-04 | -6.140327E-06 | -4.1612768E-06 | 2.3115545E-07 | -1.6254452E-08 | 1.0451228E-09 | 1.180296E-10 |
| 7 | 0 | -1.5588516E-05 | 0 | -4.4303415E-07 | 0 | -1.4509873E-08 | 0 | -9.3879825E-10 |
| 8 | 0 | -5.5755903E-05 | 0 | -2.0708562E-07 | 0 | -4.1970916E-08 | 0 | -2.5018576E-10 |
| 15 | 0 | -5.7918958E-06 | 0 | -3.2772965E-09 | 0 | 8.2732195E-11 | 0 | -2.1084905E-11 |
| 16 | 0 | 8.1280485E-05 | 0 | -6.4729384E-08 | 0 | 1.5206699E-09 | 0 | -4.6742172E-11 |

| surface | A11 | A12 |
|---|---|---|
| 3 | 3.1138299E-13 | 7.1974291E-14 |
| 4 | -1.5826384E-11 | -5.5780145E-13 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 15 | 0 | 0 |
| 16 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.304 | mm | 0.0412 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 19.132 | mm | 0.0765 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
