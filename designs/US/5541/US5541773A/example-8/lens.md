# Zoom lens for a compact camera, 6 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-8
- source: US5541773A
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 28.11 to 13.84
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm film camera. Two groups: the first is positive, the second negative;
zooming changes the one space between them. 6 elements, 3 aspheric surfaces.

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

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 28.11 | 16.569 | 8.48 |
| 2 | 58.6 | 5.3 | 19.93 | 9.2187 | 25.98 |
| 3 | 87.3 | 8 | 13.84 | 4.389 | 51.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -601.6186 | 1.697 | 1.52540 / 56.25 | element 1, asphere |
| 2 | -305.8471 | 5.763 | air | asphere |
| 3 | -154.9839 | 2.814 | 1.74950 / 35.27 | element 2 |
| 4 | 27.3482 | 2.742 | 1.51633 / 64.15 | element 3 |
| 5 | -27.7756 | 0.7 | air |  |
| 6 | infinity | 1 | air | stop |
| 7 | 73.35 | 2.15 | 1.50378 / 66.81 | element 4 |
| 8 | -26.5899 | d8 | air |  |
| 9 | -79.0261 | 3.364 | 1.63980 / 34.48 | element 5 |
| 10 | -21.4393 | 3.965 | air |  |
| 11 | -13.2391 | 1.506 | 1.75500 / 52.33 | element 6, asphere |
| 12 | 136.4861 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.5417 | -2.4124E-04 | -3.4102E-07 | 8.8744E-09 | 2.0211E-11 |
| 2 | -11.0283 | -2.1236E-04 | -2.9449E-09 | 1.0644E-08 | -2.2049E-11 |
| 11 | 0 | 3.8597E-05 | 1.1052E-07 | 3.9029E-10 | 6.9659E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.7074 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 1.0548 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 1.5714 | printed | lens table of Example 8 in text.md |
| bf_1 | back focal distance | position 1 | 8.48 | mm | 0.02 | printed | lens table of Example 8 in text.md |
| bf_2 | back focal distance | position 2 | 25.98 | mm | 0.026 | printed | lens table of Example 8 in text.md |
| bf_3 | back focal distance | position 3 | 51.66 | mm | 0.052 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 73.35 for the radius of surface 7, with two decimals only, and an apostrophe in
  place of the minus sign of surface 11. As printed the back focal distances are 1 percent too short
  (8.39, 25.78, 51.22 mm), so one number is slightly wrong; 73.96 for surface 7 would give the
  printed ones. Nothing was changed, so `bf_1`, `bf_2` and `bf_3` are doubtful.
- The table of the zoom spaces names d6. It is d8, the space that the lens table marks as variable.
- The focal lengths in the head of the table are the design values; the calculated ones are up to
  1.2 percent off.
- The table was read by an AI from the text of the patent and traced before it was taken.
