# Zoom lens, 11 elements, 6.69 to 50.54 mm, f/1.83 to 2.43

- lens: US5285317A/example-5
- source: US5285317A
- example: Example 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.69 to 50.54
- f_number: 1.83 to 2.43
- half_field_deg: 25.21 to 3.57
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements and
1 aspheric surface. The focal length is 6.69 to 50.54 mm at f/1.83 to 2.43, with a half field of
25.21 to 3.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.69 | 1.83 | 25.21 | 1 | 13.667 | 3.909 | 1.34 | 0.09948547 |
| 2 | 18.4 | 2.23 | 9.71 | 8.237 | 6.43 | 7.228 | 5.257 | 0.100282 |
| 3 | 50.54 | 2.43 | 3.57 | 13.667 | 1 | 13.322 | 4.593 | 0.1004926 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.5416 | 1 | 1.78472 / 25.71 | element 1 |
| 2 | 22.6581 | 6.1 | 1.6223 / 53.2 | element 2 |
| 3 | -41.984 | 0.15 | air |  |
| 4 | 17.7103 | 3.4 | 1.6223 / 53.2 | element 3 |
| 5 | 45.8593 | d5 | air |  |
| 6 | 46.3086 | 0.8423 | 1.60311 / 60.7 | element 4 |
| 7 | 6.1788 | 2.5 | air |  |
| 8 | -6.4674 | 0.8 | 1.60311 / 60.7 | element 5 |
| 9 | 9.9355 | 2.9405 | 1.84666 / 23.88 | element 6 |
| 10 | 103.2042 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 49.2768 | 2.4 | 1.51633 / 64.15 | element 7 |
| 13 | -21.6882 | 0.2 | air |  |
| 14 | 14.6171 | 3 | 1.51633 / 64.15 | element 8 |
| 15 | -143.1952 | 0.2 | air |  |
| 16 | 7.8174 | 4.6991 | 1.51633 / 64.15 | element 9 |
| 17 | 276.0987 | 0.4717 | air |  |
| 18 | -52.138 | 1 | 1.78472 / 25.71 | element 10 |
| 19 | 6.4186 | d19 | air |  |
| 20 | 7.585 | 3.3 | 1.51633 / 64.15 | element 11, asphere |
| 21 | -400.1371 | d21 | air |  |
| 22 | infinity | 5.1 | 1.54771 / 62.83 | filter or cover plate |
| 23 | infinity | 1.21 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 | filter or cover plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 20 | 0 | -3.2744E-04 | -8.5716E-07 | -7.3694E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.69 | mm | 0.0268 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 18.4 | mm | 0.0736 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 50.54 | mm | 0.202 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent text heads the aspheric terms of this example "12th surface". They belong to surface
  20: the lens table marks that one as aspheric, the text says that only the front surface of the
  fourth lens unit is aspheric here, and only there do the terms make the light sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
