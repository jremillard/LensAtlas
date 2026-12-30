# Zoom lens, 2 elements, 29.46 to 36.78 mm

- lens: US5552936A/example-1
- source: US5552936A
- example: Example 1 in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.46 to 36.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Two-unit zoom lens". It has 2 elements
and 4 aspheric surfaces. The focal length is 29.46 to 36.78 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses k for 1 + K; its k is reduced by 1 here. As printed k = 0.01 to 1.35 for the main
  surface, the light is sharp only this way.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d4 |
|---|---|---|---|
| 1 | 29.46 | 2.75 | 29.99 |
| 2 | 36.78 | 1.5 | 35.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.1709 | 1.5 | 1.49244 / 57.6 | element 1, asphere |
| 2 | 7.2408 | d2 | air | asphere |
| 3 | 4.2297 | 3 | 1.49244 / 57.6 | element 2, asphere |
| 4 | 12.6767 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 175.53195 | -7.4128485E-07 | -2.41373E-06 | 1.3239E-08 |
| 2 | -3.950346 | 1.6162511E-03 | -4.1115E-06 | -5.7203E-10 |
| 3 | 0.353396 | -1.1546089E-04 | 1.2114E-04 | -3.0397E-06 |
| 4 | 35.169838 | 6.4312386E-04 | 1.4773E-04 | 1.63517E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.46 | mm | 0.118 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 29.99 | mm | 0.05 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 36.78 | mm | 0.147 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 35.25 | mm | 0.05 | printed | Example 1 in text.md |
| element_1 | focal length of element 1 |  | -16.07 | mm | 0.0643 | printed | text.md |
| element_2 | focal length of element 2 |  | 11.54 | mm | 0.0462 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved: its radius is -125 mm.
- The diaphragm moves with the second lens; the text does not say where it stands.
- Three powers of ten are misprinted in the aspheric table: a3 of R2 (10^-1, used 10^-10), a1 of R4
  (10^4, used 10^-4) and a2 of R4 (10^4, used 10^-4). The other two examples have these powers for
  the same terms, and only with them the light is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
