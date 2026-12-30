# Zoom lens, 12 elements, 7.2 to 13.6 mm, f/3.55 to 4.55

- lens: US9989742B2/table-10
- source: US9989742B2
- example: Table 10, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 13.6
- f_number: 3.55 to 4.55
- half_field_deg: 48.435 to 30.145
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging device, and method for
manufacturing the optical system". It has 12 elements and 3 aspheric surfaces. The focal length is
7.2 to 13.6 mm at f/3.55 to 4.55, with a half field of 48.435 to 30.145 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d9 | d11 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.55 | 48.435 | 2.002 | 14.725 | 5.585 | 8.95 |
| 2 | 9.2 | 3.85 | 40.895 | 6.557 | 8.893 | 4.566 | 11.247 |
| 3 | 13.6 | 4.55 | 30.145 | 9.751 | 1.6 | 3.468 | 16.443 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.7198 | 7.4084 | 1.5168 / 63.88 | element 1 |
| 2 | 85.2163 | d2 | air |  |
| 3 | 40.9646 | 1.6 | 1.69412 / 53.35 | element 2 |
| 4 | 9.2893 | 8.51 | air | asphere |
| 5 | -185.386 | 1 | 1.77387 / 47.25 | element 3 |
| 6 | 13.9269 | 4.1 | air | asphere |
| 7 | 59.8385 | 1 | 1.49782 / 82.57 | element 4 |
| 8 | 14.0189 | 3.55 | 1.834 / 37.18 | element 5 |
| 9 | 123.5879 | d9 | air |  |
| 10 | 79.9753 | 1.35 | 1.58144 / 40.98 | element 6 |
| 11 | -39.3744 | d11 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 13.2562 | 2 | 1.49782 / 82.57 | element 7 |
| 14 | -15.04 | 0.8 | 1.744 / 44.8 | element 8 |
| 15 | 26.7221 | 1.33 | air |  |
| 16 | 13.3337 | 0.8 | 1.85026 / 32.35 | element 9 |
| 17 | 10.0972 | 3.15 | 1.5168 / 63.88 | element 10 |
| 18 | -24.7694 | 4.44 | air |  |
| 19 | 53.6117 | 4 | 1.49782 / 82.57 | element 11 |
| 20 | -10.0893 | 1 | 1.77387 / 47.25 | element 12 |
| 21 | -46.0788 | d21 | air | asphere |
| 22 | infinity | 2.79 | 1.5168 / 64.11 |  |
| 23 | infinity | 2.162 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -2.1413 | 2.64855E-04 | -1.3881E-06 | 1.32889E-08 | -6.76083E-11 |
| 6 | -5.2267 | 2.73709E-04 | -1.40274E-06 | 1.65481E-08 | -4.59585E-11 |
| 21 | -0.2452 | 1.41639E-04 | 1.03122E-06 | -6.77508E-09 | 2.70786E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.05 | printed | lens table of Table 10 in text.md |
| f_2 | focal length | position 2 | 9.2 | mm | 0.05 | printed | lens table of Table 10 in text.md |
| f_3 | focal length | position 3 | 13.6 | mm | 0.0544 | printed | lens table of Table 10 in text.md |
| ih_1 | image height of the chief ray, magnitude | 48.435 deg, position 1 | 8 | mm | 0.16 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints three positions for use under water, with other spaces. They are not in
  this file.
