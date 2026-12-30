# Zoom lens, 11 elements, 28.81 to 102.93 mm, f/2.88 to 8.25

- lens: US5153776A/example-2
- source: US5153776A
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.81 to 102.93
- f_number: 2.88 to 8.25
- half_field_deg: 38.3 to 11.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 11
elements and 1 aspheric surface. The focal length is 28.81 to 102.93 mm at f/2.88 to 8.25, with a
half field of 38.3 to 11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 28.81 | 2.88 | 38.3 | 28.5 | 12.77 | 6.5 |
| 2 | 54.39 | 5.08 | 21.8 | 19.45 | 4.95 | 32.15 |
| 3 | 102.93 | 8.25 | 11.8 | 1.5 | 2.7 | 64.84 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.502 | 1.8 | 1.7725 / 49.66 | element 1 |
| 2 | 35.208 | 12.66 | air |  |
| 3 | -58.027 | 1.4 | 1.72916 / 54.68 | element 2 |
| 4 | -1402.14 | 0.43 | air |  |
| 5 | 144.15 | 3.31 | 1.78472 / 25.68 | element 3 |
| 6 | -342.728 | d6 | air |  |
| 7 | 32.964 | 2.23 | 1.49831 / 65.03 | element 4 |
| 8 | 96.707 | 0.09 | air |  |
| 9 | 20.343 | 3.33 | 1.50137 / 56.4 | element 5 |
| 10 | 130.602 | 3.25 | air |  |
| 11 | -25.793 | 1.2 | 1.80518 / 25.43 | element 6 |
| 12 | 372.173 | 1 | air |  |
| 13 | 410.989 | 4 | 1.50137 / 56.4 | element 7 |
| 14 | -24.801 | 0.2 | air |  |
| 15 | 78.978 | 3.8 | 1.53172 / 48.9 | element 8 |
| 16 | -36.188 | 0.5 | air | asphere |
| 17 | infinity | d17 | air | stop |
| 18 | -26.112 | 3.02 | 1.69895 / 30.12 | element 9 |
| 19 | -16.544 | 2.3 | air |  |
| 20 | -18.568 | 1.5 | 1.7725 / 49.66 | element 10 |
| 21 | -32.31 | 3.63 | air |  |
| 22 | -14.514 | 1.7 | 1.7725 / 49.66 | element 11 |
| 23 | -48.465 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 1.972E-05 | 1.227E-08 | 1.3245E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.81 | mm | 0.115 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.5 | mm | 0.02 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 54.39 | mm | 0.218 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.15 | mm | 0.02 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 102.93 | mm | 0.412 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 64.84 | mm | 0.02 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms E, F and G are of 4th, 6th and 8th order; the text gives the formula without a
  conic constant.
- The heading of the aspheric terms says "8th surface" and prints all three with a minus sign. The
  lens table marks surface 16 as aspheric. Only at surface 16 and with plus signs (E = +1.9720 x
  10^-5 and so on) the light is sharp, within 0.4 mm at all three positions; with the printed place
  and signs it misses the focus by 6 to 36 mm. Surface 16 with plus signs is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
