# Camera lens, 14 elements, 20.43 mm, f/2.84

- lens: US4957355A/embodiment-3
- source: US4957355A
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.43
- f_number: 2.84
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 14 elements and 1
aspheric surface. The focal length is 20.43 mm at f/2.84, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.829 | 5.35 | 1.48749 / 70.24 | element 1 |
| 2 | 134.005 | 0.1 | air |  |
| 3 | 25.199 | 1.5 | 1.79504 / 28.61 | element 2 |
| 4 | 10.862 | 5.35 | air |  |
| 5 | 38.806 | 1.3 | 1.67025 / 57.58 | element 3 |
| 6 | 12.467 | 3.2 | air |  |
| 7 | 262.298 | 2.15 | 1.80458 / 25.49 | element 4 |
| 8 | -100.528 | 0.55 | air |  |
| 9 | -375.086 | 1.4 | 1.7481 / 52.28 | element 5 |
| 10 | 13.868 | 5.35 | 1.6727 / 32.16 | element 6 |
| 11 | -51.061 | 0.1 | air |  |
| 12 | 41.413 | 3.5 | 1.6727 / 32.16 | element 7 |
| 13 | 602.176 | 1.1 | air |  |
| 14 | -27.056 | 3.4 | 1.59507 / 35.51 | element 8 |
| 15 | -15.804 | 2.7 | air |  |
| 16 | -38.208 | 3.75 | 1.78797 / 47.53 | element 9 |
| 17 | -16.474 | 1.2 | 1.7847 / 26.07 | element 10 |
| 18 | 103.533 | 1.05 | air |  |
| 19 | 152.349 | 3.2 | 1.50137 / 56.46 | element 11 |
| 20 | -20.336 | 3.3105 | air |  |
| 21 | -80 | 1.8 | 1.49108 / 57.57 | element 12 |
| 22 | -80.001 | 1.5974 | air | asphere |
| 23 | -83.42 | 6 | 1.6968 / 55.61 | element 13 |
| 24 | -14.454 | 1.6 | 1.71736 / 29.48 | element 14 |
| 25 | -27.124 | 38.1052 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 2.149E-05 | -4.244E-09 | 5.386E-10 | -2.685E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.43 | mm | 0.0817 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 38.1052 | mm | 0.12258 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for a distant object. The text also prints the spaces for the nearest object.
- The text prints k = 1.0 for the asphere. By its equation this is a sphere as the base (conic
  constant 0).
- The stop lies in the space behind surface 15; its place there is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
