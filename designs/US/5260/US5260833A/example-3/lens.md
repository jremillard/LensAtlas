# Zoom lens, 6 elements, 38 to 102 mm, f/3.6 to 8.1

- lens: US5260833A/example-3
- source: US5260833A
- example: Example 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 102
- f_number: 3.6 to 8.1
- half_field_deg: 29.1 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 38 to 102 mm at f/3.6 to 8.1, with a half field of 29.1 to
11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 38 | 3.6 | 29.1 | 2 | 13.97 | 8.5 |
| 2 | 60 | 5.2 | 19.5 | 7.81 | 8.16 | 24.62 |
| 3 | 102 | 8.1 | 11.9 | 12.47 | 3.5 | 54.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.431 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | -656.466 | 0.2 | air |  |
| 3 | 22.259 | 3.92 | 1.58913 / 61.2 | element 2 |
| 4 | -193.075 | d4 | air |  |
| 5 | 31.683 | 2.5 | 1.73077 / 40.5 | element 3, asphere |
| 6 | 12.063 | 1 | air | asphere |
| 7 | 36.333 | 7.5 | 1.58913 / 61.2 | element 4 |
| 8 | -13.056 | d8 | air |  |
| 9 | -23 | 2.97 | 1.48749 / 70.2 | element 5, asphere |
| 10 | -30.68 | 2.94 | air |  |
| 11 | -14.596 | 1.4 | 1.56907 / 71.3 | element 6 |
| 12 | -329.137 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -4.211486E-04 | 9.0193505E-07 | 0 |
| 6 | 0 | -4.5457599E-04 | 2.2145289E-06 | 0 |
| 9 | 0 | 3.8145979E-05 | -2.008477E-08 | 2.7896596E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.228 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.62 | mm | 0.36 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.9 | mm | 0.612 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
