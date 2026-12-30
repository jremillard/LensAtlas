# Zoom lens, 9 elements, 16.5 to 48.497 mm, f/3.59 to 6.49

- lens: US9541768B2/embodiment-6
- source: US9541768B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 48.497
- f_number: 3.59 to 6.49
- half_field_deg: 43.59 to 16.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and electronic apparatus".
It has 9 elements and 7 aspheric surfaces. The focal length is 16.5 to 48.497 mm at f/3.59 to 6.49,
with a half field of 43.59 to 16.57 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.59 | 43.59 | 20.918 | 4.422 | 3.11 | 18.149 |
| 2 | 26.5 | 4.61 | 29.07 | 10.249 | 6.293 | 11.781 | 20.549 |
| 3 | 48.497 | 6.49 | 16.57 | 0.762 | 8.108 | 17.601 | 42.921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.587 | 1.65 | 1.83481 / 42.71 | element 1 |
| 2 | 11.323 | 7.748 | air |  |
| 3 | -72.114 | 1.18 | 1.6935 / 53.19 | element 2, asphere |
| 4 | 41 | 1.819 | air | asphere |
| 5 | 33.871 | 4 | 1.84667 / 23.79 | element 3 |
| 6 | 205.069 | d6 | air |  |
| 7 | 16.767 | 3.8 | 1.58913 / 61.15 | element 4, asphere |
| 8 | -102.514 | 4.454 | air | asphere |
| 9 | infinity | 0.8 | air | stop |
| 10 | 2065.337 | 1.5 | 1.72 / 41.98 | element 5 |
| 11 | 10.833 | 5.2 | 1.497 / 81.59 | element 6 |
| 12 | -22.551 | 0.8 | air |  |
| 13 | 30.982 | 3.73 | 1.48749 / 70.42 | element 7 |
| 14 | 1029.635 | d14 | air |  |
| 15 | -104.322 | 1.2 | 1.76802 / 49.24 | element 8, asphere |
| 16 | 27.665 | d16 | air | asphere |
| 17 | -74.947 | 2.23 | 1.61881 / 63.86 | element 9 |
| 18 | -27.598 | d18 | air | asphere |
| 19 | infinity | 2 | 1.5168 / 64.21 |  |
| 20 | infinity | 0.558 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.09207E-05 | -2.38358E-10 | 8.70393E-10 | -1.00456E-11 |
| 4 | 0 | -1.31438E-05 | -1.3305E-07 | 1.2584E-09 | -1.89108E-11 |
| 7 | 0 | -2.12033E-05 | -2.37949E-07 | 3.92621E-09 | -8.9928E-11 |
| 8 | 0 | 1.37854E-05 | -2.1293E-07 | 2.96535E-09 | -8.54743E-11 |
| 15 | 0 | 1.8326E-05 | -1.76437E-07 | 1.42427E-08 | -1.96087E-10 |
| 16 | 0 | 4.00964E-05 | -2.29874E-07 | 1.40155E-08 | -1.90432E-10 |
| 18 | 0 | -4.52742E-06 | -1.3649E-08 | -5.25177E-12 | -1.13011E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.025 | mm | 0.0801 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 22.425 | mm | 0.0897 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 48.497 | mm | 0.194 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 44.798 | mm | 0.179 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 20.1754). The
  printed values are the sum of the last printed spaces, that is, the place of the image plane; the
  paraxial focus lies about 0.1 mm behind it, as usual for a best-focus image plane.
