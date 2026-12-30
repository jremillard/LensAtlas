# Projection zoom lens with an image inside, 20 elements, 8.42 to 8.39 mm, f/2.4

- lens: US11347026B2/example-3
- source: US11347026B2
- example: Example 3, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 8.42 to 8.39
- f_number: 2.4
- half_field_deg: 59.42 to 59.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Canon from the patent "Imaging optical system and
image projection apparatus". It has 20 elements with 5 aspheric surfaces. The focal length is 8.42
to 8.39 mm at f/2.4, with a half field of 59.42 to 59.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d13 | d15 | d19 | d21 | object distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.42 | 2.4 | 59.42 | 8.523 | 52.774 | 32.906 | 6.697 | 814 |
| 2 | 8.45 | 2.4 | 59.34 | 9.015 | 52.956 | 32.2 | 6.73 | 465 |
| 3 | 8.39 | 2.4 | 59.5 | 8.038 | 52.594 | 33.602 | 6.666 | 3489 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.3554 | 4 | 1.6779 / 55.34 |  |
| 2 | 31.205 | 7.1 | air |  |
| 3 | 78.5644 | 3.5 | 1.58313 / 59.38 | asphere |
| 4 | 13.4435 | 24.2 | air | asphere |
| 5 | -16.7984 | 1.5 | 1.84666 / 23.78 |  |
| 6 | 71.6405 | 5 | 1.59349 / 67.00 |  |
| 7 | -13.7363 | 0.5 | air |  |
| 8 | 66.1095 | 6.5 | 1.59349 / 67.00 |  |
| 9 | -18.666 | 1.4 | 1.84666 / 23.78 |  |
| 10 | 71.4182 | 6.5 | 1.59349 / 67.00 |  |
| 11 | -31.0369 | 22 | air |  |
| 12 | 93.2048 | 8.5 | 1.80809 / 22.76 |  |
| 13 | -163.9735 | d13 | air |  |
| 14 | 36.283 | 10 | 1.90366 / 31.31 | asphere |
| 15 | 100.7872 | d15 | air |  |
| 16 | 77.6926 | 3 | 1.58313 / 59.38 | asphere |
| 17 | 14.1781 | 16.6 | air | asphere |
| 18 | -314.3393 | 7.5 | 1.83481 / 42.72 |  |
| 19 | -35.8417 | d19 | air |  |
| 20 | 46.3412 | 5.5 | 1.48749 / 70.24 |  |
| 21 | -153.2806 | d21 | air |  |
| 22 | 551.6416 | 1.5 | 1.48749 / 70.24 |  |
| 23 | 27.3601 | 4.8 | 1.80809 / 22.76 |  |
| 24 | 69.1086 | 12.9 | air |  |
| 25 | infinity | 8 | air | stop |
| 26 | -218.1221 | 1.5 | 1.84666 / 23.78 |  |
| 27 | 29.2867 | 6 | 1.48749 / 70.24 |  |
| 28 | -27.3685 | 3.5 | air |  |
| 29 | -18.4841 | 1.5 | 1.90366 / 31.31 |  |
| 30 | 86.6773 | 6.5 | 1.51633 / 64.14 |  |
| 31 | -28.7807 | 0.5 | air |  |
| 32 | 369.8007 | 9.5 | 1.43875 / 94.66 |  |
| 33 | -25.2545 | 3.8 | air |  |
| 34 | 62.2259 | 5.8 | 1.7725 / 49.60 |  |
| 35 | infinity | 8.06 | air |  |
| 36 | infinity | 38.7 | 1.5168 / 64.21 | plane plate |
| 37 | infinity | 19.5 | 1.84139 / 24.56 | plane plate |
| 38 | infinity | 5.85 | air |  |
| 39 | infinity | -0.0036 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.23482E-05 | -2.84117E-08 | 3.8426E-11 | -2.47414E-14 | 0 |
| 4 | -0.584328 | -4.57376E-05 | 1.85652E-07 | -6.68736E-10 | 2.49098E-13 | 0 |
| 14 | 0 | -2.80744E-06 | -3.10707E-10 | -1.83015E-12 | 1.45035E-15 | -1.30506E-18 |
| 16 | 0 | -4.24838E-05 | 7.20396E-08 | -1.15539E-10 | 1.40383E-13 | 0 |
| 17 | -0.428203 | -8.67428E-05 | 3.23464E-08 | 1.17289E-10 | -8.48144E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 8.42 | mm | 0.0337 | printed | Table 3 |
| f_2 | focal length (absolute value) | position 2 | 8.45 | mm | 0.0338 | printed | Table 3 |
| f_3 | focal length (absolute value) | position 3 | 8.39 | mm | 0.0336 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The three positions are the printed projection distances: reference, near and far.
- The patent prints aspheric terms of about 1E-30 and smaller. They have no effect and are left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
