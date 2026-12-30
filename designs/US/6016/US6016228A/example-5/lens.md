# Zoom lens, 7 elements, 8.9 to 26.699 mm, f/2.803 to 4.416

- lens: US6016228A/example-5
- source: US6016228A
- example: Example 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.9 to 26.699
- f_number: 2.803 to 4.416
- half_field_deg: 34.195 to 11.708
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 8.9 to 26.699 mm at f/2.803 to 4.416, with a half field of
34.195 to 11.708 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d13 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.9 | 2.803 | 34.195 | 1 | 18.799 | 15.637 | 5.363 | 14.952 | 1.999671 |
| 2 | 15.4 | 3.02 | 20.02 | 12.535 | 7.264 | 12.496 | 5.029 | 18.427 | 1.999864 |
| 3 | 26.699 | 4.416 | 11.708 | 16.106 | 3.693 | 2 | 7.764 | 26.188 | 1.998637 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.7492 | 5 | 1.6968 / 55.53 | element 1 |
| 2 | 161.9148 | d2 | air |  |
| 3 | 24.2833 | 1.6 | 1.6968 / 55.53 | element 2 |
| 4 | 12.8835 | 5.2105 | air |  |
| 5 | -57.3267 | 1.3 | 1.6968 / 55.53 | element 3 |
| 6 | 14.5752 | 4.5523 | air |  |
| 7 | 17.8323 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 27.1091 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.7156 | 5 | 1.49241 / 57.66 | element 5, asphere |
| 11 | -28.6168 | 0.15 | air |  |
| 12 | 50.124 | 1 | 1.84666 / 23.78 | element 6 |
| 13 | 13.1907 | d13 | air |  |
| 14 | 29.056 | 4.5 | 1.49241 / 57.66 | element 7, asphere |
| 15 | -19.9778 | d15 | air |  |
| 16 | infinity | 1.14 | 1.54771 / 62.84 | filter or cover plate |
| 17 | infinity | 0.81 | 1.54771 / 62.84 | filter or cover plate |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 1.6 | 1.514 / 75 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.3295E-04 | -4.9679E-07 | -9.0848E-10 | -4.599E-11 |
| 14 | 0 | -4.7875E-05 | -1.9958E-08 | 2.8214E-09 | -1.2863E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 15.4 | mm | 0.0616 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 26.699 | mm | 0.107 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
