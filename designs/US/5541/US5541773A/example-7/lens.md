# Zoom lens for a compact camera, 6 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-7
- source: US5541773A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 27.87 to 13.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm film camera. Two groups: the first is positive, the second negative;
zooming changes the one space between them. 6 elements, 2 aspheric surfaces.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 27.87 | 14.344 | 9.32 |
| 2 | 58.6 | 5.3 | 19.93 | 7.7455 | 26.51 |
| 3 | 87.3 | 8 | 13.85 | 3.2397 | 52.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.514 | 3 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 30.0239 | 3.241 | air |  |
| 3 | -120.0437 | 4.133 | 1.74950 / 35.27 | element 2 |
| 4 | 30.0346 | 2.966 | 1.46450 / 65.94 | element 3 |
| 5 | -37.11 | 0.348 | air |  |
| 6 | 179.0379 | 2.846 | 1.50378 / 66.81 | element 4 |
| 7 | -15.5612 | 1.149 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -43.9333 | 4.024 | 1.61293 / 37.00 | element 5 |
| 10 | -17.6226 | 3.901 | air |  |
| 11 | -11.2977 | 1.506 | 1.69680 / 55.52 | element 6, asphere |
| 12 | 1225.6345 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.0167 | -6.6871E-05 | -3.5691E-07 | -4.1682E-09 | 2.4435E-11 |
| 11 | -0.4267 | 1.8106E-05 | -1.4726E-07 | 5.3742E-09 | -3.079E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.7074 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 1.0548 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 1.5714 | printed | lens table of Example 7 in text.md |
| bf_1 | back focal distance | position 1 | 9.32 | mm | 0.02 | printed | lens table of Example 7 in text.md |
| bf_2 | back focal distance | position 2 | 26.51 | mm | 0.027 | printed | lens table of Example 7 in text.md |
| bf_3 | back focal distance | position 3 | 52.35 | mm | 0.052 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths in the head of the table are the design values; the calculated ones are up to
  0.8 percent off, in most examples alike. The printed back focal distances follow to 0.02 mm, which
  proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
