# Zoom lens, 7 elements, 4.77 to 16.22 mm, f/2.93 to 5.87

- lens: US7817350B2/example-ii
- source: US7817350B2
- example: Example II, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.77 to 16.22
- f_number: 2.93 to 5.87
- half_field_deg: 38.23 to 12.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 5 aspheric surfaces. The focal length is 4.77 to 16.22 mm at f/2.93 to 5.87,
with a half field of 38.23 to 12.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.77 | 2.93 | 38.235 | 14.45 | 2.64 | 4.75 | 0.416180 |
| 2 | 8.72 | 3.98 | 22.71 | 5.98 | 9.26 | 3.5 | 0.408428 |
| 3 | 16.22 | 5.87 | 12.475 | 0.96 | 18.74 | 1.76 | 0.440507 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120 | 1.06 | 1.8047 / 41 | element 1 |
| 2 | 5.422 | 2.158 | air | asphere |
| 3 | 13.035 | 1.764 | 1.9972 / 20.6 | element 2, asphere |
| 4 | 41.661 | d4 | air |  |
| 5 | infinity | 0.67 | air | stop |
| 6 | 4.827 | 1.389 | 1.8047 / 41 | element 3, asphere |
| 7 | 26.757 | 0.305 | air |  |
| 8 | 27.097 | 0.916 | 1.72916 / 54.7 | element 4 |
| 9 | -15.495 | 0.4 | 1.7552 / 27.5 | element 5 |
| 10 | 4.22 | 0.497 | air |  |
| 11 | 15.897 | 0.892 | 1.52996 / 55.8 | element 6, asphere |
| 12 | -11.144 | d12 | air |  |
| 13 | 23.104 | 1.52 | 1.66547 / 55.2 | element 7 |
| 14 | -30.387 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.37 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -3.95446 | 2.79257E-03 | -1.30036E-04 | 5.53364E-06 | -1.39941E-07 | 1.45996E-09 |
| 3 | -19.3004 | 1.31757E-03 | -6.73598E-05 | 3.02681E-06 | -7.7452E-08 | 8.09353E-10 |
| 6 | -0.720684 | 2.30291E-04 | 1.02773E-04 | -3.91601E-05 | 8.41609E-06 | -6.70427E-07 |
| 11 | 0 | -2.64377E-04 | -4.45967E-05 | 4.81903E-08 | 9.20816E-08 | 0 |
| 14 | 0 | 3.2497E-04 | -6.33529E-05 | 7.12831E-06 | -3.80055E-07 | 7.60719E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.77 | mm | 0.0191 | printed | lens table of Example II in text.md |
| f_2 | focal length | position 2 | 8.72 | mm | 0.0349 | printed | lens table of Example II in text.md |
| f_3 | focal length | position 3 | 16.22 | mm | 0.0649 | printed | lens table of Example II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
