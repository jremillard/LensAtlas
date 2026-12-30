# Binocular telescope with image stabilizer, 7.9 times, table 4

- lens: US6392804B1/table-4
- source: US6392804B1
- example: Embodiment 4, table 4, in text.md
- type: telescope
- elements: 8
- surfaces: sphere, even asphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

One half of a pair of binoculars by Asahi Kogaku that keeps the picture still when the hand
shakes: the first lens moves sideways. The table shows it in the middle. The prisms that turn the
picture upright are listed as plane blocks, so the light path is unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is
  the distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21, the pupil of the eye, diameter 3.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.853 | 4.5 | 1.49176 / 57.4 | element 1 |
| 2 | -99.683 | 2.65 | air |  |
| 3 | 1301.8 | 4.37 | 1.51633 / 64.1 | element 2 |
| 4 | -45.801 | 0.5 | air |  |
| 5 | -46.568 | 3 | 1.60342 / 38 | element 3 |
| 6 | 72.836 | 25.02 | air |  |
| 7 | infinity | 34 | 1.56883 / 56.3 | erecting prism, unfolded |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 32 | 1.56883 / 56.3 | erecting prism, unfolded |
| 10 | infinity | 8.01 | air |  |
| 11 | -12.346 | 4 | 1.49176 / 57.4 | element 4 |
| 12 | -17.374 | 10.79 | air |  |
| 13 | 23.936 | 6.77 | 1.49176 / 57.4 | element 5 |
| 14 | -10.075 | 0.7 | air |  |
| 15 | -11.19 | 2 | 1.58547 / 29.9 | element 6 |
| 16 | 25.294 | 0.2 | air |  |
| 17 | 24.157 | 6.2 | 1.49176 / 57.4 | element 7 |
| 18 | -15.26 | 0.5 | air |  |
| 19 | 22.703 | 3.5 | 1.60311 / 60.7 | element 8 |
| 20 | -75.123 | 15 | air |  |
| 21 | infinity | 0 | air | stop, pupil of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 2.520000E-06 | -2.720000E-10 |
| 12 | 0 | -9.816000E-05 | -4.227000E-07 |
| 14 | -1 | -4.600000E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beam_ratio | height of a real ray parallel to the axis at surface 1 (12 mm), divided by its height at surface 3 | ray height 12 mm, for an exit pupil of 3 mm | 1.083 |  | 0.004 | printed | condition (3) in Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 6 is printed as -72.836 and taken as +72.836. With it the light
  leaves with -1.00 dioptre and the magnification is 7.94, like the 8 times of the sister patent
  US6226123B1; as printed no picture is formed at the eye.
- The distance of the eye behind the last lens is not printed; 15 mm is assumed. No other value
  depends on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
