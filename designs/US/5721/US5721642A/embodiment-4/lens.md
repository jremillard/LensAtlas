# Zoom lens, 14 elements, 19.556 to 34 mm, f/2.88

- lens: US5721642A/embodiment-4
- source: US5721642A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 19.556 to 34
- f_number: 2.88
- half_field_deg: 47.675 to 32.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 14 elements and 1 aspheric
surface. The focal length is 19.556 to 34 mm at f/2.88, with a half field of 47.675 to 32.17
degrees. The table gives 8 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d13 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.5 | infinity | 2.88 | 47.675 | 19.64565 | 3.52598 | 1.3 | 9.03027 | 39.07638 |
| 2 | 24 | infinity | 2.88 | 42.59 | 13.03788 | 7.52908 | 3.48108 | 6.84919 | 41.6804 |
| 3 | 28 | infinity | 2.88 | 37.38 | 7.41693 | 9.88906 | 5.93295 | 4.39732 | 44.94034 |
| 4 | 34 | infinity | 2.88 | 32.17 | 1.0609 | 10.32421 | 8.33028 | 2 | 50.85893 |
| 5 | 19.556 | 360.9506 | not given | not given | 22.17212 | 0.9995 | 1.3 | 9.03027 | 39.07638 |
| 6 | 22.879 | 360.9513 | not given | not given | 15.5172 | 5.04976 | 3.48108 | 6.84919 | 41.68041 |
| 7 | 26.61 | 360.9523 | not given | not given | 9.8974 | 7.4086 | 5.93295 | 4.39732 | 44.94035 |
| 8 | 32.067 | 360.9546 | not given | not given | 3.58791 | 7.79719 | 8.33028 | 2 | 50.85895 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.9194 | 2.5 | 1.77279 / 49.5 | element 1, asphere |
| 2 | 18.7365 | 12.6821 | air |  |
| 3 | -82.5205 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 43.4952 | 3.4977 | air |  |
| 5 | -238.6736 | 2.7663 | 1.75692 / 31.6 | element 3 |
| 6 | -83.8838 | 0.2 | air |  |
| 7 | 38.0192 | 3.5274 | 1.75692 / 31.6 | element 4 |
| 8 | 77.9821 | d8 | air |  |
| 9 | 48.0044 | 1.2 | 1.71736 / 29.5 | element 5 |
| 10 | 24.7177 | 9.0251 | 1.5186 / 70 | element 6 |
| 11 | -58.6904 | d11 | air |  |
| 12 | 40.7663 | 2.7567 | 1.713 / 53.9 | element 7 |
| 13 | 118.4476 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -40.4319 | 1.2 | 1.7481 / 52.3 | element 8 |
| 16 | 28.4761 | 3.2726 | 1.80518 / 25.4 | element 9 |
| 17 | 189.1119 | d17 | air |  |
| 18 | 57.0051 | 3.7547 | 1.65844 / 50.8 | element 10 |
| 19 | -58.5179 | 1.5 | air |  |
| 20 | 56.2881 | 2 | 1.7847 / 26.1 | element 11 |
| 21 | 27.4966 | 1.8584 | air |  |
| 22 | 117.3432 | 2.913 | 1.79668 / 45.4 | element 12 |
| 23 | -113.2325 | 0.2 | air |  |
| 24 | 618.0544 | 5.9171 | 1.6228 / 57 | element 13 |
| 25 | -19.9986 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | -51.7194 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.0841E-06 | 7.804E-09 | -1.3893E-11 | 2.1905E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 4 in text.md |
| f_4 | focal length | position 4 | 34 | mm | 0.136 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness behind surface 21 is printed as "85.84". Used here: 1.8584 (embodiments 1 and 2 have
  1.8153 and 1.9865 there). With it all four focal lengths and the near positions come out as
  printed.
- The radius of surface 3 is printed as "-82.520.5". Used here: -82.5205.
- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
