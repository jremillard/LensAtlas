# Zoom lens for a compact camera, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-2
- source: US5541773A
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 27.7 to 13.84
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm film camera. Two groups: the first is positive, the second negative;
zooming changes the one space between them. 5 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 27.7 | 15.429 | 8.38 |
| 2 | 58.6 | 5.3 | 19.83 | 7.6729 | 26.8 |
| 3 | 87.3 | 8 | 13.84 | 2.3269 | 54.57 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.85 | 2.972 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 20.596 | 3.95 | air |  |
| 3 | 158.2728 | 1.488 | 1.76182 / 26.55 | element 2 |
| 4 | 19.5147 | 5.479 | 1.53172 / 48.90 | element 3 |
| 5 | -13.6443 | 1.02 | air | asphere |
| 6 | infinity | d6 | air | stop |
| 7 | -29.9941 | 2.8 | 1.59551 / 39.21 | element 4 |
| 8 | -17.4046 | 4.529 | air |  |
| 9 | -12.0415 | 1.5 | 1.61700 / 62.79 | element 5, asphere |
| 10 | -505.1517 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3644 | -7.56E-05 | -6.5928E-07 | -3.6358E-09 | -1.7207E-12 |
| 5 | 0 | -7.761E-06 | 4.2218E-08 | -8.5332E-09 | 8.3842E-11 |
| 9 | 0 | 3.5031E-05 | 1.9579E-07 | -2.0278E-11 | 2.3826E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.7074 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 1.0548 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 1.5714 | printed | lens table of Example 2 in text.md |
| bf_1 | back focal distance | position 1 | 8.38 | mm | 0.02 | printed | lens table of Example 2 in text.md |
| bf_2 | back focal distance | position 2 | 26.8 | mm | 0.027 | printed | lens table of Example 2 in text.md |
| bf_3 | back focal distance | position 3 | 54.57 | mm | 0.055 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With -1.7207E-11 instead of -1.7207E-12 for A10 of surface 1 the light spots at the edge of the
  picture would be up to four times smaller. This is not proven, so the printed number is kept.
- The focal lengths in the head of the table are the design values; the calculated ones are up to
  1.3 percent off, in most examples alike. The printed back focal distances follow to 0.02 mm, which
  proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
