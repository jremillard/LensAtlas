# Zoom lens, 9 elements, 37.59 to 77.61 mm, f/3.3 to 6.8

- lens: US5000549A/example-3
- source: US5000549A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.59 to 77.61
- f_number: 3.3 to 6.8
- half_field_deg: 29.9 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens for stabilizing the image". It has
9 elements and 2 aspheric surfaces. The focal length is 37.59 to 77.61 mm at f/3.3 to 6.8, with a
half field of 29.9 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d18 |
|---|---|---|---|---|---|
| 1 | 37.59 | 3.3 | 29.9 | 14.42 | 10.35881 |
| 2 | 50.65 | not given | not given | 8.37 | 24.52413 |
| 3 | 77.61 | 6.8 | 15.6 | 2.32 | 53.76975 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.78 | 3 | 1.5927 / 35.3 | element 1 |
| 2 | 13.46 | 2.16 | air |  |
| 3 | -32.18 | 1.2 | 1.816 / 46.6 | element 2 |
| 4 | 43.18 | 0.55 | air |  |
| 5 | -72.88 | 0.7 | 1.741 / 52.6 | element 3 |
| 6 | 50.87 | 2.8 | 1.69895 / 30.1 | element 4 |
| 7 | -26.02 | 1.19 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 17.54 | 3.8 | 1.53375 / 55.5 | element 5 |
| 10 | -16.39 | 0 | air |  |
| 11 | -16.39 | 1.7 | 1.84666 / 23.9 | element 6 |
| 12 | -209.52 | 4.58 | air |  |
| 13 | 55.67 | 3 | 1.6228 / 57 | element 7 |
| 14 | -26.42 | d14 | air | asphere |
| 15 | -59.77 | 4.5 | 1.80518 / 25.4 | element 8 |
| 16 | -20.07 | 2.73 | air |  |
| 17 | -13.31 | 1.5 | 1.83481 / 42.7 | element 9, asphere |
| 18 | 2842.11 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 3.237E-05 | 3.067E-08 | -1.222E-11 | 6.164E-12 |
| 17 | 0 | 3.297E-05 | 1.627E-07 | -1.032E-09 | 1.646E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.59 | mm | 0.15 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 50.65 | mm | 0.203 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 77.61 | mm | 0.31 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- B to E are the terms of 4th to 10th order of the aspheres.
- Part of the first lens group moves sideways to hold the picture still. The table shows it centred.
- The table was read by an AI from the text of the patent and traced before it was taken.
