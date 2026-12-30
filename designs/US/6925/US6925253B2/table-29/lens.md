# Zoom lens for a digital still camera, 5.298-15.93 mm, f/2.71-4.81, table 29

- lens: US6925253B2/table-29
- source: US6925253B2
- example: Table 29 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.298 to 15.93
- f_number: 2.71 to 4.81
- half_field_deg: 31.94 to 11.37
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 10 elements and 3 aspheric surfaces. The focal length is 5.298 to
15.93 mm at f/2.71 to 4.81, with a half field of 31.94 to 11.37 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.298 | 2.71 | 31.94 | 18.812 | 3.887 | 1 | 2.519391 |
| 2 | 9.188 | 3.47 | 19.36 | 7.387 | 8.784 | 1 | 2.518395 |
| 3 | 15.93 | 4.81 | 11.37 | 0.8 | 17.273 | 1 | 2.516387 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.89 | 1.2 | 1.66549 / 55.4 | element 1 |
| 2 | 6.39 | 2.477 | air | asphere |
| 3 | infinity | 1.15 | 1.755 / 52.3 | element 2 |
| 4 | 18.112 | 2.512 | air |  |
| 5 | 15.39 | 2.146 | 1.74077 / 27.8 | element 3 |
| 6 | 62.385 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 7.999 | 2.2 | 1.66549 / 55.4 | element 4, asphere |
| 9 | infinity | 0.777 | air |  |
| 10 | 10.599 | 2.2 | 1.6968 / 55.5 | element 5 |
| 11 | 78.018 | 0.98 | 1.80518 / 25.5 | element 6 |
| 12 | 5.699 | 0.959 | air |  |
| 13 | 24.202 | 2 | 1.60602 / 57.8 | element 7, asphere |
| 14 | -63.985 | d14 | air |  |
| 15 | 21.761 | 1.9 | 1.6968 / 55.5 | element 8 |
| 16 | -20.418 | 0.6 | 1.69895 / 30.1 | element 9 |
| 17 | -72.103 | d17 | air |  |
| 18 | infinity | 2.22 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.337747 | -2.55648E-05 | -2.51707E-06 | 1.26933E-07 | -3.17465E-09 |
| 8 | -0.141801 | -1.19954E-04 | 3.34983E-06 | -5.87463E-07 | 2.64426E-08 |
| 13 | 0 | -3.59554E-04 | -1.02563E-05 | -1.19869E-06 | 5.88132E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.298 | mm | 0.0212 | printed | Table 29 in text.md |
| f_2 | focal length | position 2 | 9.188 | mm | 0.0368 | printed | Table 29 in text.md |
| f_3 | focal length | position 3 | 15.93 | mm | 0.0637 | printed | Table 29 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
