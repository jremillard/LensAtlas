# Zoom lens with an aspheric front lens, 35.7 to 68.6 mm, embodiment 6

- lens: US5321553A/embodiment-6
- source: US5321553A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.7 to 68.7
- f_number: 3.5 to 4.5
- half_field_deg: 31.5 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for single-lens reflex cameras, by Nikon. The concave side of the front negative lens is
an asphere that needs only a cone constant and small corrections.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d21 |
|---|---|---|---|---|---|---|
| 1 | 35.7 | 3.5 | 31.5 | 51.091 | 17.078 | 38.270534 |
| 2 | 51.6 | not given | not given | 26.932 | 18.712 | 48.609005 |
| 3 | 68.7 | 4.5 | 17.5 | 13.46 | 20.516 | 59.353093 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60 | 1.5 | 1.67025 / 46.44 | element 1 |
| 2 | 26.376 | 10 | air | asphere |
| 3 | 157.982 | 5 | 1.86074 / 17.24 | element 2 |
| 4 | -169.173 | 1.5 | air |  |
| 5 | -101.291 | 1.8 | 1.64 / 48.73 | element 3 |
| 6 | 91.01 | d6 | air |  |
| 7 | 40.317 | 1.5 | 1.75692 / 24.34 | element 4 |
| 8 | 18.766 | 4.5 | 1.58913 / 49.49 | element 5 |
| 9 | -168.123 | 3 | air |  |
| 10 | -390.738 | 1.5 | 1.79504 / 21.79 | element 6 |
| 11 | 54.969 | 0.2 | air |  |
| 12 | 27.489 | 4 | 1.80454 / 30.98 | element 7 |
| 13 | -508.325 | d13 | air |  |
| 14 | -432.862 | 4 | 1.59319 / 54.6 | element 8 |
| 15 | -32.058 | 1 | air |  |
| 16 | -19.259 | 2 | 1.74443 / 39.59 | element 9 |
| 17 | 45.99 | 2.5 | air |  |
| 18 | -119.823 | 2.5 | 1.7481 / 42.04 | element 10 |
| 19 | -60.302 | 0.2 | air |  |
| 20 | 81.507 | 4 | 1.7481 / 42.04 | element 11 |
| 21 | -62.109 | d21 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.26 | 3.644E-07 | 5.873E-10 | -9.242E-13 | 1E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.7 | mm | 0.143 | printed | table |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | table |
| f_3 | focal length | position 3 | 68.7 | mm | 0.275 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
