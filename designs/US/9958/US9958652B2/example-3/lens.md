# Projection lens, 19 elements, 8.751 mm, f/2.8

- lens: US9958652B2/example-3
- source: US9958652B2
- example: Example 3, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8.751
- f_number: 2.8
- half_field_deg: 59.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Imaging optical system, image projection optical system
and image projection apparatus". It has 19 elements with 6 aspheric surfaces. The focal length is
8.751 mm at f/2.8, with a half field of 59.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 840 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.951 | 3.5 | 1.812 / 25.42 |  |
| 2 | 33.995 | 5.2 | air |  |
| 3 | 79.064 | 4 | 1.585 / 59.38 | asphere |
| 4 | 12.738 | 26.49 | air | asphere |
| 5 | 103.803 | 2.5 | 1.854 / 23.78 |  |
| 6 | 16.864 | 7.8 | 1.595 / 67.00 |  |
| 7 | -15.524 | 0.57 | air |  |
| 8 | -12.983 | 1.2 | 1.854 / 23.78 |  |
| 9 | 40.272 | 7.2 | 1.595 / 67.00 |  |
| 10 | -19.236 | 0.5 | air |  |
| 11 | 79.18 | 9.3 | 1.44 / 94.94 |  |
| 12 | -24.638 | 18.25 | air |  |
| 13 | 60.437 | 5.75 | 1.816 / 22.76 |  |
| 14 | -656.264 | 0.5 | air |  |
| 15 | 25.611 | 6.5 | 1.812 / 25.42 |  |
| 16 | 45.98 | 19.9 | air |  |
| 17 | -38.862 | 1.5 | 1.518 / 64.14 |  |
| 18 | 34.255 | 10.55 | air |  |
| 19 | 288.093 | 3.5 | 1.533 / 55.90 | asphere |
| 20 | 41.39 | 7.9 | air | asphere |
| 21 | -131.475 | 7.9 | 1.854 / 23.78 |  |
| 22 | -26.862 | 0.5 | air |  |
| 23 | 20.778 | 7.1 | 1.776 / 49.60 |  |
| 24 | 50.363 | 13.64 | air |  |
| 25 | infinity | 4.95 | air | stop |
| 26 | -15.246 | 1.3 | 1.812 / 25.42 |  |
| 27 | infinity | 4.2 | 1.591 / 61.13 |  |
| 28 | -20 | 3.79 | air |  |
| 29 | -17.277 | 1.2 | 1.725 / 34.71 |  |
| 30 | 30.708 | 8 | 1.518 / 64.14 |  |
| 31 | -25.435 | 0.5 | air |  |
| 32 | 51.638 | 10.5 | 1.595 / 67.00 |  |
| 33 | -34.36 | 0.8 | air |  |
| 34 | -100.132 | 6.2 | 1.585 / 59.38 | asphere |
| 35 | -31.433 | 3 | air | asphere |
| 36 | infinity | 32.87 | 1.518 / 64.14 | plane plate |
| 37 | infinity | 2 | air |  |
| 38 | infinity | 17.7 | 1.812 / 25.43 | plane plate |
| 39 | infinity | 5.2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.0647E-05 | -5.6495E-08 | 1.4268E-10 | -2.5261E-13 | 2.1153E-16 | -2.8793E-20 | -7.8945E-23 |
| 4 | -0.6019 | -6.3577E-05 | 3.0741E-07 | -1.3791E-09 | 4.8096E-12 | -2.4438E-14 | 6.5846E-17 | -6.8633E-20 |
| 19 | 0 | 6.639E-05 | -1.6847E-07 | -8.0455E-10 | -5.2939E-12 | 9.4671E-14 | -3.9802E-16 | 5.8023E-19 |
| 20 | 0 | 8.4774E-05 | -5.1733E-07 | 1.5365E-09 | -1.1629E-11 | 8.7673E-14 | -3.0403E-16 | 3.9255E-19 |
| 34 | 0 | -1.8655E-05 | -4.8786E-08 | 2.3689E-10 | -6.7464E-13 | 1.6178E-15 | 1.9887E-18 | -7.2994E-21 |
| 35 | 0 | -4.2054E-06 | -2.9125E-08 | 7.6152E-11 | 4.32E-13 | -2.9895E-15 | 9.9719E-18 | -1.067E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.751 | mm | 0.035 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
