# Zoom lens, 7 elements, 8.9 to 26.7 mm, f/2.8 to 4.246

- lens: US6016228A/example-3
- source: US6016228A
- example: Example 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.9 to 26.7
- f_number: 2.8 to 4.246
- half_field_deg: 33.647 to 11.784
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 7 elements and 4
aspheric surfaces. The focal length is 8.9 to 26.7 mm at f/2.8 to 4.246, with a half field of 33.647
to 11.784 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.9 | 2.8 | 33.647 | 1.022 | 18.573 | 13.776 | 4.445 | 11.868 | 1.999875 |
| 2 | 15.4 | 3.363 | 19.906 | 10.519 | 9.076 | 6.666 | 7.421 | 16.001 | 2.000266 |
| 3 | 26.7 | 4.246 | 11.784 | 17.595 | 2 | 2 | 5.748 | 22.341 | 1.999663 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.2121 | 6 | 1.49216 / 57.5 | element 1, asphere |
| 2 | -64.6133 | d2 | air |  |
| 3 | -126.0608 | 1.6 | 1.49216 / 57.5 | element 2 |
| 4 | 14.0489 | 11.0637 | air | asphere |
| 5 | -12.0152 | 1.5 | 1.48749 / 70.21 | element 3 |
| 6 | -168.0278 | 2 | 1.84666 / 23.78 | element 4 |
| 7 | -37.6785 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 10.2335 | 7.4642 | 1.49216 / 57.5 | element 5, asphere |
| 10 | -31.1103 | 0.15 | air |  |
| 11 | 31.1135 | 1 | 1.84666 / 23.78 | element 6 |
| 12 | 10.3337 | d12 | air |  |
| 13 | 15.4408 | 4.5 | 1.49216 / 57.5 | element 7, asphere |
| 14 | -32.4998 | d14 | air |  |
| 15 | infinity | 1.6 | 1.5242 / 70.21 | filter or cover plate |
| 16 | infinity | 2.63 | 1.54425 / 67.01 | filter or cover plate |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 1 | 1.5 / 60.01 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.4607E-06 | 8.7595E-10 | 1.4591E-11 | -4.0171E-14 |
| 4 | 0 | -5.9752E-05 | -1.1184E-07 | -2.6701E-09 | -6.9575E-12 |
| 9 | 0 | -1.1563E-04 | -5.8566E-07 | -3.0848E-09 | -4.8687E-11 |
| 13 | 0 | -5.1534E-05 | 1.9734E-07 | -7.5561E-09 | 7.3471E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 15.4 | mm | 0.0616 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 26.7 | mm | 0.107 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
