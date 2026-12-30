# Zoom lens, 18 elements, 18.602 to 193.945 mm, f/3.61 to 5.77

- lens: US7457049B2/table-13
- source: US7457049B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.602 to 193.945
- f_number: 3.61 to 5.77
- half_field_deg: 37.455 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "High magnification zoom lens". It has 18
elements and 3 aspheric surfaces. The focal length is 18.602 to 193.945 mm at f/3.61 to 5.77, with a
half field of 37.455 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.602 | 3.61 | 37.455 | 2.376 | 23.912 | 7.504 | 34.411 | 2.1301 |
| 2 | 60.053 | 5.4 | 13.35 | 29.289 | 10.05 | 2.916 | 61.254 | 2.14124 |
| 3 | 193.945 | 5.77 | 4.2 | 53.248 | 1 | 1.6 | 75.899 | 2.13675 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.458 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 64.301 | 7.46 | 1.49700 / 81.6 | element 2 |
| 3 | -943.418 | 0.1 | air |  |
| 4 | 58.051 | 5.52 | 1.72916 / 54.7 | element 3 |
| 5 | 173.390 | d5 | air |  |
| 6 | 207.725 | 0.02 | 1.53610 / 41.2 | element 4, asphere |
| 7 | 94.222 | 1 | 1.83500 / 43 | element 5 |
| 8 | 13.999 | 6.61 | air |  |
| 9 | -31.219 | 1 | 1.80420 / 46.5 | element 6 |
| 10 | 39.255 | 0.1 | air |  |
| 11 | 30.356 | 5.13 | 1.84666 / 23.8 | element 7 |
| 12 | -30.356 | 1.73 | air |  |
| 13 | -19.325 | 1 | 1.77250 / 49.6 | element 8 |
| 14 | -60.302 | d14 | air |  |
| 15 | infinity | 0.6 | air | stop |
| 16 | 39.252 | 0.2 | 1.53610 / 41.2 | element 9, asphere |
| 17 | 49.693 | 3.13 | 1.49700 / 81.6 | element 10 |
| 18 | -80.102 | 0.1 | air |  |
| 19 | 23.346 | 4.93 | 1.48749 / 70.4 | element 11 |
| 20 | -34.273 | 0.69 | air |  |
| 21 | -30.598 | 1 | 1.83400 / 37.3 | element 12 |
| 22 | 72.621 | d22 | air |  |
| 23 | 35.402 | 0.2 | 1.53610 / 41.2 | element 13, asphere |
| 24 | 50.956 | 4.01 | 1.57099 / 50.9 | element 14 |
| 25 | -33.910 | 0.1 | air |  |
| 26 | 87.874 | 2.88 | 1.54814 / 45.8 | element 15 |
| 27 | -76.004 | 1.24 | air |  |
| 28 | -171.585 | 1 | 1.83400 / 37.3 | element 16 |
| 29 | 22.760 | 1.59 | air |  |
| 30 | 120.663 | 4.58 | 1.54814 / 45.8 | element 17 |
| 31 | -20.146 | 1 | 1.69895 / 30.1 | element 18 |
| 32 | -37.636 | d32 | air |  |
| 33 | 4.00 | 1.5168 | air |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1 | 2.06855E-05 | -5.38985E-08 | 1.95853E-10 | -2.96967E-13 |
| 16 | -1 | 3.41143E-06 | -1.49099E-07 | 2.45487E-09 | -1.38191E-11 |
| 23 | -1 | -2.79691E-05 | 6.98254E-08 | -5.05665E-10 | 1.45373E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.602 | mm | 0.0744 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 60.053 | mm | 0.24 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 193.945 | mm | 0.776 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
