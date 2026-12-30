# Zoom lens, 5 elements, 39.16 to 87 mm, f/3.6 to 8

- lens: US5463499A/example-6
- source: US5463499A
- example: Example 6 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.16 to 87
- f_number: 3.6 to 8
- half_field_deg: 28.3 to 13.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 39.16 to 87 mm at f/3.6 to 8, with a half
field of 28.3 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 39.16 | 3.6 | 28.3 | 7.8 | 12.63 |
| 2 | 60 | 5.5 | 19.6 | 3.83 | 29.87 |
| 3 | 87 | 8 | 13.9 | 1.51 | 52.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.23 | 1.5 | 1.801 / 35 | element 1, asphere |
| 2 | 25.22 | 2.8 | 1.60311 / 60.7 | element 2 |
| 3 | -188.485 | 6.29 | air | asphere |
| 4 | 36.285 | 3.5 | 1.55963 / 61.2 | element 3 |
| 5 | -19.279 | d5 | air | asphere |
| 6 | -168.929 | 3 | 1.58547 / 29.9 | element 4, asphere |
| 7 | -53.327 | 4.81 | air |  |
| 8 | -10.072 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | -53.268 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.5064565E-04 | -1.1185335E-06 | 5.42979E-09 |
| 3 | 0 | -1.8686928E-04 | -1.1629641E-06 | 1.4898899E-08 |
| 5 | 0 | 5.3898116E-05 | 3.759279E-07 | -7.5734043E-09 |
| 6 | 0 | 7.6097797E-05 | 2.1590713E-07 | 3.9379218E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.16 | mm | 0.157 | printed | Example 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 12.63 | mm | 0.23496 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Example 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.87 | mm | 0.36 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | Example 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 52.2 | mm | 0.522 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 6 is printed as 0.21590713 x 10^-4. Used here: 0.21590713 x 10^-6. With the printed
  power the image is 50 mm away for the rays of the edge at the long end, with the corrected one
  they come together.
- The table was read by an AI from the text of the patent and traced before it was taken.
