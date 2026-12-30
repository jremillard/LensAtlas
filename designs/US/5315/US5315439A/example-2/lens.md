# Zoom lens, 10 elements, 28.8 to 78.11 mm, f/3.5 to 8.5

- lens: US5315439A/example-2
- source: US5315439A
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 78.11
- f_number: 3.5 to 8.5
- half_field_deg: 37.1 to 15.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 1 aspheric surface. The focal length is 28.8 to 78.11 mm at f/3.5 to 8.5, with a half
field of 37.1 to 15.2 degrees. The table gives 3 positions.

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
| 1 | 28.8 | 3.5 | 37.1 | 3.29 | 10.78 | 8.31 |
| 2 | 50 | 5.8 | 22.9 | 6.78 | 5.28 | 26.61 |
| 3 | 78.11 | 8.5 | 15.2 | 9.69 | 2.4 | 49.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 334.8 | 0.1 | air |  |
| 3 | 69.12 | 4.07 | 1.7725 / 49.6 | element 2 |
| 4 | -48.983 | d4 | air |  |
| 5 | -18.86 | 1.35 | 1.83481 / 42.7 | element 3 |
| 6 | 10.968 | 4.5 | 1.80518 / 25.4 | element 4 |
| 7 | -294.907 | 2.81 | air |  |
| 8 | 20.253 | 4.57 | 1.48749 / 70.2 | element 5 |
| 9 | -10.902 | 2 | 1.80518 / 25.4 | element 6 |
| 10 | -29.73 | 1.05 | air |  |
| 11 | 66 | 2.73 | 1.58913 / 61.2 | element 7 |
| 12 | -16.568 | d12 | air | asphere |
| 13 | -265 | 3.22 | 1.80518 / 25.4 | element 8 |
| 14 | -20.983 | 0.1 | air |  |
| 15 | -38.129 | 1.3 | 1.834 / 37.2 | element 9 |
| 16 | 103.398 | 3.93 | air |  |
| 17 | -12.734 | 1.4 | 1.7725 / 49.6 | element 10 |
| 18 | -894.708 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 6.518794E-05 | -5.0080477E-08 | 1.0270326E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.31 | mm | 0.1728 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26.61 | mm | 0.3 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 78.11 | mm | 0.312 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.8 | mm | 0.46866 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The powers of ten of A4 and A6 are missing in the text of the patent. Used here: 10^-4 and 10^-7,
  with which the rays come together at all three positions.
- The index of the lens in front of surface 18 is printed as 177250. Used here: 1.77250.
- The table was read by an AI from the text of the patent and traced before it was taken.
