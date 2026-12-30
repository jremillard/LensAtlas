# Zoom lens, 6 elements, 37.99 to 102 mm, f/3.8 to 8.2

- lens: US5260833A/example-1
- source: US5260833A
- example: Example 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.99 to 102
- f_number: 3.8 to 8.2
- half_field_deg: 29.2 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 37.99 to 102 mm at f/3.8 to 8.2, with a half field of 29.2 to
11.8 degrees. The table gives 3 positions.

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
| 1 | 37.99 | 3.8 | 29.2 | 2 | 14.6 | 8.5 |
| 2 | 60 | 5.4 | 19.4 | 8.36 | 8.24 | 24.29 |
| 3 | 102 | 8.2 | 11.8 | 13.6 | 3 | 53.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.849 | 1.5 | 1.834 / 37.2 | element 1 |
| 2 | -120.146 | 0.2 | air |  |
| 3 | 22.585 | 4.92 | 1.48749 / 70.2 | element 2 |
| 4 | -126.251 | d4 | air |  |
| 5 | 27.245 | 2.5 | 1.834 / 37.2 | element 3, asphere |
| 6 | 12.806 | 1.41 | air |  |
| 7 | 213.136 | 6.88 | 1.62299 / 58.1 | element 4, asphere |
| 8 | -12.198 | d8 | air |  |
| 9 | -22.397 | 3.03 | 1.48749 / 70.2 | element 5, asphere |
| 10 | -21.089 | 2.85 | air |  |
| 11 | -12.899 | 1.25 | 1.56907 / 71.3 | element 6 |
| 12 | -468.504 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.0748329E-04 | -2.6813269E-06 | 0 |
| 7 | 0 | 2.2180924E-04 | 3.1810508E-06 | 0 |
| 9 | 0 | 5.0355359E-05 | 1.0192653E-07 | 5.3810163E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.99 | mm | 0.152 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.22794 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.29 | mm | 0.36 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 53.68 | mm | 0.612 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
