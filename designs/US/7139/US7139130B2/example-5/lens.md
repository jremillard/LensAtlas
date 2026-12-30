# Zoom lens, 13 elements, 6.016 to 70.908 mm, f/2.858 to 2.892

- lens: US7139130B2/example-5
- source: US7139130B2
- example: Numerical example 5, tables 16 to 18 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.016 to 70.908
- f_number: 2.858 to 2.892
- half_field_deg: 32 to 2.87
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, and optical
apparatus using the same". It has 13 elements and 3 aspheric surfaces. The focal length is 6.016 to
70.908 mm at f/2.858 to 2.892, with a half field of 32 to 2.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.016 | 2.858 | 32 | 0.7 | 35.55 | 10.433 | 2 | 3.919169 |
| 2 | 33.595 | 2.916 | 6.049 | 27.688 | 8.562 | 4.478 | 7.956 | 3.91698 |
| 3 | 70.908 | 2.892 | 2.87 | 34.15 | 2.1 | 8.392 | 4.041 | 3.917942 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.521 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 41.189 | 7.8 | 1.497 / 81.6 | element 2 |
| 3 | -202.582 | 0.15 | air |  |
| 4 | 34.383 | 4.7 | 1.7725 / 49.6 | element 3 |
| 5 | 82.773 | d5 | air |  |
| 6 | 82.773 | 0.7 | 1.835 / 42.7 | element 4 |
| 7 | 7.916 | 4.8 | air |  |
| 8 | -29 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | -500 | 0.26 | air |  |
| 10 | 34.185 | 2.8 | 1.84666 / 23.8 | element 6 |
| 11 | -27.799 | 1.25 | 1.60602 / 57.5 | element 7 |
| 12 | 43 | d12 | air | asphere |
| 13 | infinity | 1.7 | air | stop |
| 14 | 13.466 | 1.8 | 1.72916 / 54.7 | element 8 |
| 15 | 413.357 | 4.56 | air |  |
| 16 | 15.37 | 1.9 | 1.66547 / 55.2 | element 9, asphere |
| 17 | -700 | 0.7 | 1.84666 / 23.8 | element 10 |
| 18 | 12.477 | d18 | air |  |
| 19 | 16.956 | 2.45 | 1.6968 / 55.5 | element 11 |
| 20 | -16.956 | 1.2 | 1.835 / 42.7 | element 12 |
| 21 | 100 | 2.25 | 1.5145 / 63.1 | element 13 |
| 22 | -32.044 | d22 | air | asphere |
| 23 | infinity | 2.7 | 1.51633 / 64 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -8.99303E-05 | 5.69615E-07 | -6.03117E-08 | 1.892E-09 | -4.94814E-11 | 9.88839E-13 | -9.96777E-15 |
| 16 | -3.49357 | -7.73408E-06 | -6.03776E-07 | 4.22809E-08 | -1.35753E-08 | 4.95999E-10 | 3.03157E-11 | -1.63321E-12 |
| 22 | 0 | 7.00962E-05 | -2.91375E-06 | 5.67294E-08 | 2.65666E-09 | 1.24278E-10 | -2.38056E-11 | 6.21427E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.016 | mm | 0.0241 | printed | Numerical example 5, tables 16 to 18 in text.md |
| f_2 | focal length | position 2 | 33.595 | mm | 0.134 | printed | Numerical example 5, tables 16 to 18 in text.md |
| f_3 | focal length | position 3 | 70.908 | mm | 0.284 | printed | Numerical example 5, tables 16 to 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
