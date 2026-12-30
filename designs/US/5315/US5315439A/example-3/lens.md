# Zoom lens, 10 elements, 28.9 to 78.03 mm, f/3.5 to 8.5

- lens: US5315439A/example-3
- source: US5315439A
- example: Example 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 78.03
- f_number: 3.5 to 8.5
- half_field_deg: 36.9 to 15.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 1 aspheric surface. The focal length is 28.9 to 78.03 mm at f/3.5 to 8.5, with a half
field of 36.9 to 15.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.5 | 36.9 | 3.47 | 10.43 | 8.46 |
| 2 | 50.03 | 5.8 | 23 | 6.85 | 4.99 | 26.81 |
| 3 | 78.03 | 8.5 | 15.3 | 9.62 | 2.15 | 50.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.73 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 140.769 | 0.15 | air |  |
| 3 | 61.864 | 4.2 | 1.7725 / 49.6 | element 2 |
| 4 | -47.498 | d4 | air |  |
| 5 | -17.836 | 1.3 | 1.83481 / 42.7 | element 3 |
| 6 | 12.322 | 4.3 | 1.80518 / 25.4 | element 4 |
| 7 | -176.071 | 2.48 | air |  |
| 8 | 18.502 | 6.42 | 1.48749 / 70.2 | element 5 |
| 9 | -11.136 | 1.9 | 1.80518 / 25.4 | element 6 |
| 10 | -28.879 | 0.1 | air |  |
| 11 | 65.143 | 2.6 | 1.58913 / 61.2 | element 7 |
| 12 | -17.705 | d12 | air | asphere |
| 13 | -280.995 | 3.2 | 1.80518 / 25.4 | element 8 |
| 14 | -21.084 | 0.1 | air |  |
| 15 | -40.78 | 1.3 | 1.83481 / 42.7 | element 9 |
| 16 | 98.461 | 3.83 | air |  |
| 17 | -12.63 | 1.4 | 1.804 / 46.6 | element 10 |
| 18 | -346.647 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 6.5631E-05 | -4.88378E-08 | 7.39501E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.46 | mm | 0.1734 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 50.03 | mm | 0.2 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.81 | mm | 0.30018 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 78.03 | mm | 0.312 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.19 | mm | 0.46818 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The powers of ten of A4 and A6 are missing in the text of the patent. Used here: 10^-4 and 10^-7,
  with which the rays come together at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
