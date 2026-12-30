# Zoom lens, 9 elements, 39.3 to 111 mm, f/4 to 9

- lens: US5793533A/example-3
- source: US5793533A
- example: Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 111
- f_number: 4 to 9
- half_field_deg: 28.2 to 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 3 aspheric surfaces. The focal length is 39.3 to 111 mm at f/4 to 9, with a half field
of 28.2 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.9 behind surface 12, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4 | 28.2 | 3.19 | 13.91 | 10.91 |
| 2 | 65 | 6 | 17.9 | 9.67 | 7.44 | 28.15 |
| 3 | 111 | 9 | 10.9 | 14.51 | 2.59 | 58.15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | -46.204 | 0.1 | air |  |
| 3 | 31.342 | 3.47 | 1.48749 / 70.2 | element 2 |
| 4 | -57.377 | d4 | air |  |
| 5 | -16.256 | 1.4 | 1.717 / 47.9 | element 3 |
| 6 | 16.256 | 1.84 | 1.80518 / 25.4 | element 4 |
| 7 | 37.98 | 0.31 | air |  |
| 8 | 20.75 | 1.4 | 1.68893 / 31.1 | element 5 |
| 9 | 9.914 | 3.27 | 1.6223 / 53.2 | element 6 |
| 10 | -102.539 | 0.2 | air |  |
| 11 | 53.188 | 2.93 | 1.58913 / 61.2 | element 7 |
| 12 | -17.646 | d12 | air | asphere |
| 13 | -131.719 | 2.94 | 1.58547 / 29.9 | element 8, asphere |
| 14 | -28.238 | 3.18 | air | asphere |
| 15 | -11.336 | 1.5 | 1.7725 / 49.6 | element 9 |
| 16 | -210 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 6.30085E-05 | -5.16754E-08 | 1.05593E-09 | 0 |
| 13 | -1 | 4.76345E-05 | 3.65195E-07 | -4.53219E-09 | 4.32496E-11 |
| 14 | 0 | -2.39783E-05 | 1.29833E-07 | -2.65741E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.91 | mm | 0.2358 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 65 | mm | 0.26 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.15 | mm | 0.39 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 111 | mm | 0.444 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.15 | mm | 0.666 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A6 of surface 14 is printed as -0.129833E-06. Used here: +0.129833E-06. As printed the
  light at the edge of the beam crosses the axis 1.9 mm from the focus at the longest focal length,
  with the plus sign 0.2 mm; the other three examples stay below 0.15 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
