# Camera lens, 9 elements, 1 mm, f/1.4

- lens: US3915558A/example-8
- source: US3915558A
- example: Example 8 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 9 elements
and one aspheric surface. The focal length is 1 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.11788 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3325 | 0.06327 | 1.5827 / 46.5 | element 1 |
| 2 | 0.9281 | 0.32654 | air |  |
| 3 | 1.3301 | 0.09243 | 1.5481 / 45.8 | element 2 |
| 4 | 0.9281 | 0.33507 | air |  |
| 5 | 1.3016 | 0.18569 | 1.713 / 53.9 | element 3 |
| 6 | -11.273 | 0.08308 | air |  |
| 7 | -47.565 | 0.1348 | 1.713 / 53.9 | element 4 |
| 8 | -2.0928 | 0.00138 | air |  |
| 9 | 0.7809 | 0.18377 | 1.713 / 53.9 | element 5 |
| 10 | 0.8332 | 0.23576 | air |  |
| 11 | -6.91 | 0.06768 | 1.5481 / 45.8 | element 6, asphere |
| 12 | 1.1271 | 0.12765 | air |  |
| 13 | -1.1854 | 0.04429 | 1.8467 / 23.8 | element 7 |
| 14 | 1.3987 | 0.19917 | 1.7883 / 47.4 | element 8 |
| 15 | -0.9416 | 0.01706 | air |  |
| 16 | 8.825 | 0.10536 | 1.7883 / 47.4 | element 9 |
| 17 | -1.50293 | 0.98567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 11 | -1 | -7.934085E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 0.98567 | mm | 0.003 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 11; the text gives the coefficients of the front surface of the fifth component
  behind the lens table. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1 is the
  reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and A4, A6
  and so on are the printed c_2, c_3 and so on.
- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
