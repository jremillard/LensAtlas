# Zoom lens, 10 elements, 28.88 to 77.91 mm, f/3.5 to 8.5

- lens: US5315439A/example-1
- source: US5315439A
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.88 to 77.91
- f_number: 3.5 to 8.5
- half_field_deg: 37.1 to 15.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 1 aspheric surface. The focal length is 28.88 to 77.91 mm at f/3.5 to 8.5, with a half
field of 37.1 to 15.3 degrees. The table gives 3 positions.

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
| 1 | 28.88 | 3.5 | 37.1 | 3.84 | 10.7 | 8.28 |
| 2 | 50 | 5.8 | 23 | 8.42 | 5.03 | 26.54 |
| 3 | 77.91 | 8.5 | 15.3 | 12.08 | 2.05 | 49.56 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.536 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -790.451 | 0.1 | air |  |
| 3 | 88.87 | 3.64 | 1.7725 / 49.6 | element 2 |
| 4 | -53.33 | d4 | air |  |
| 5 | -19.164 | 1.35 | 1.83481 / 42.7 | element 3 |
| 6 | 11.464 | 4.5 | 1.80518 / 25.4 | element 4 |
| 7 | -410.506 | 2.09 | air |  |
| 8 | 18.604 | 5.25 | 1.48749 / 70.2 | element 5 |
| 9 | -11.019 | 2.5 | 1.80518 / 25.4 | element 6 |
| 10 | -30.809 | 0.32 | air |  |
| 11 | 53.762 | 2.88 | 1.58913 / 61.2 | element 7 |
| 12 | -17.637 | d12 | air | asphere |
| 13 | -307.85 | 3.28 | 1.80518 / 25.4 | element 8 |
| 14 | -21.476 | 0.1 | air |  |
| 15 | -41.134 | 1.3 | 1.834 / 37.2 | element 9 |
| 16 | 100.927 | 4.08 | air |  |
| 17 | -12.365 | 1.4 | 1.7725 / 49.6 | element 10 |
| 18 | -269.479 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 6.3680758E-05 | -5.3551756E-08 | 1.1152752E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.88 | mm | 0.116 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.28 | mm | 0.17328 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.54 | mm | 0.3 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 77.91 | mm | 0.312 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.56 | mm | 0.46746 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The powers of ten of A4 and A6 are missing in the text of the patent. Used here: 10^-4 and 10^-7,
  with which the rays come together at all three positions.
- A6 is printed without a sign. Used here: minus, as in examples 2 and 3; with plus the spherical
  aberration at the long end is 18 times as large.
- The table was read by an AI from the text of the patent and traced before it was taken.
