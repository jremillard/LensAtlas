# Wide-angle camera lens, 8 elements, 24.72 mm, f/1.836 to 1.979

- lens: US9541742B2/embodiment-1
- source: US9541742B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 24.72
- f_number: 1.836 to 1.979
- half_field_deg: 29.975 to 29.862
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by Samsung from the patent "Wide-angle lens system and imaging apparatus
employing the same". It has 8 elements with 4 aspheric surfaces. The focal length is 24.72 mm at
f/1.836 to 1.979, with a half field of 29.975 to 29.862 degrees. The middle group moves for
focusing. The table gives three object distances: infinity, one fortieth of life size, and 0.12
times life size.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d7 | d13 |
|---|---|---|---|---|---|---|
| 1 | 24.72 | 1.836 | 29.975 | infinity | 4.03956 | 5.26608 |
| 2 | not given | 1.838 | 30.014 | 984.30982 | 3.57376 | 5.73599 |
| 3 | not given | 1.979 | 29.862 | 203.73065 | 2.02005 | 7.43339 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 2.215 | 1.91082 / 35.25 |  |
| 2 | -53.973 | 0.421 | air |  |
| 3 | -40.238 | 0.7 | 1.64293 / 31.43 |  |
| 4 | 11.214 | 3.328 | 1.91082 / 35.25 |  |
| 5 | 92.779 | 0.529 | air |  |
| 6 | infinity | 1.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 34.848 | 2.267 | 1.85066 / 40.4 | asphere |
| 9 | -50.446 | 1.326 | air | asphere |
| 10 | -10.884 | 0.75 | 1.71979 / 27.51 |  |
| 11 | 28.227 | 1.379 | air |  |
| 12 | 47.254 | 5 | 1.85066 / 40.4 | asphere |
| 13 | -12.419 | d13 | air | asphere |
| 14 | -24.12 | 0.88 | 1.66768 / 29.95 |  |
| 15 | 50.764 | 1.934 | air |  |
| 16 | 36.501 | 4.076 | 1.79742 / 45.78 |  |
| 17 | -206.653 | 7.32 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.3759 | -1.516E-04 | -4.143E-07 | -2.915E-08 | 0 |
| 9 | -0.3626 | -2.494E-04 | 1.026E-06 | -6.47E-08 | 7.291E-10 |
| 12 | -3.133 | -9.701E-05 | 6.753E-07 | -4.756E-09 | 1.559E-11 |
| 13 | -0.4369 | 2.964E-06 | -4.365E-07 | 2.513E-09 | -5.648E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.09888 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the last thickness as 3.147, but the list of values prints 7.32 for the space
  behind the lens, and there the image lies. 7.32 is used.
- The patent prints an image height of 14.26 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
