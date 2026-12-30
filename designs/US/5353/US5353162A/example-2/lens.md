# Zoom lens, 8 elements, 36.1 to 68 mm, f/4.5 to 8.4

- lens: US5353162A/example-2
- source: US5353162A
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 68
- f_number: 4.5 to 8.4
- half_field_deg: 30.4 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 36.1 to 68 mm at f/4.5 to 8.4, with a half
field of 30.4 to 17.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 36.1 | 4.5 | 30.4 | 6.25 | 9.65 |
| 2 | 50 | 6.2 | 23.2 | 3.8 | 21.01 |
| 3 | 68 | 8.4 | 17.6 | 2.11 | 35.71 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.13 | 1.65 | 1.713 / 53.8 | element 1 |
| 2 | 29.623 | 1.44 | air | asphere |
| 3 | -16.542 | 1.4 | 1.783 / 36.1 | element 2 |
| 4 | -54.538 | 1.74 | air |  |
| 5 | -953.405 | 2.15 | 1.51742 / 52.4 | element 3 |
| 6 | -16.088 | 0.1 | air |  |
| 7 | 87.9 | 3.05 | 1.57501 / 41.5 | element 4 |
| 8 | -8.84 | 1.5 | 1.84666 / 23.8 | element 5 |
| 9 | -14.882 | d9 | air |  |
| 10 | -29.436 | 2.49 | 1.68893 / 31.1 | element 6, asphere |
| 11 | -14.413 | 2.04 | air |  |
| 12 | -9.697 | 1.35 | 1.7725 / 49.6 | element 7 |
| 13 | -35.161 | 3.82 | air |  |
| 14 | -10 | 1.43 | 1.7725 / 49.6 | element 8 |
| 15 | -17.141 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.4832392E-05 | -1.4375166E-07 | 4.0975466E-08 |
| 10 | 0 | 8.4290202E-05 | 8.3688793E-07 | 4.2091055E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.65 | mm | 0.2166 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.01 | mm | 0.3 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 35.71 | mm | 0.408 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
