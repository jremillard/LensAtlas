# Small projection lens for display glasses, 9 mm, embodiment 2

- lens: US12809172B2/embodiment-2
- source: US12809172B2
- example: Tables 3 and 4 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Six lenses for the projector in the temple of display glasses, with a filter plate in front of the
display. By Samsung Electronics Co., Ltd., from the patent "Projection lens optical system,
projection device employing the same, and wearable device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.464 behind surface 1, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/2 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.484 | 1.549 | 1.553 / 71.69 | element 1, asphere |
| 2 | -24.383 | 0.05 | air | asphere |
| 3 | 3.131 | 0.51 | 1.856 / 37 | element 2, asphere |
| 4 | 2.05 | 1.193 | air | asphere |
| 5 | -10.419 | 0.3 | 1.705 / 27.18 | element 3 |
| 6 | 10.324 | 0.187 | air |  |
| 7 | 21.506 | 0.993 | 1.883 / 40.74 | element 4 |
| 8 | -6.269 | 1.431 | air |  |
| 9 | -1.735 | 0.947 | 1.896 / 31.1 | element 5, asphere |
| 10 | -2.631 | 0.05 | air | asphere |
| 11 | 9.154 | 2.353 | 1.742 / 52.76 | element 6 |
| 12 | -37.372 | 1.125 | air |  |
| 13 | infinity | 0.11 | 1.517 / 64.17 | element 7 |
| 14 | infinity | 1.209 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.253 | 1.74E-03 | -1.4E-04 | 2.36E-04 | -2.5E-04 | 1.39E-04 | -4.41E-05 | 8.08E-06 | -7.9E-07 | 3.19E-08 |
| 2 | 0 | 6.64E-03 | -2.6E-03 | 6.67E-04 | 7.19E-05 | -1.3E-04 | 4.61E-05 | -8.13E-06 | 7.22E-07 | -2.54E-08 |
| 3 | -5.554 | 5.69E-03 | -1.2E-04 | -3.82E-03 | 3.72E-03 | -1.88E-03 | 5.67E-04 | -1.02E-04 | 1.02E-05 | -4.25E-07 |
| 4 | -1.21 | -1.23E-02 | 7.95E-03 | -7.82E-03 | 6.93E-03 | -3.82E-03 | 1.3E-03 | -2.63E-04 | 2.89E-05 | -1.35E-06 |
| 9 | -0.768 | 1.29E-02 | 3.44E-03 | -1.21E-03 | 4.19E-04 | -1.5E-04 | 3.75E-05 | -5.45E-06 | 4.3E-07 | -1.43E-08 |
| 10 | -0.868 | 5.29E-03 | 1.3E-03 | -2.7E-04 | 5.92E-05 | -1.54E-05 | 2.55E-06 | -2.39E-07 | 1.2E-08 | -2.5E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the image from the last surface | object at infinity | 1.209 | mm | 0.02 | printed | Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image follows with the object at infinity.
- At f/2 the rays of the pupil edge miss the image by up to 1 mm. The aspheric terms are printed
  with three digits and nearly cancel each other at the edge: other values that round to the same
  print change this error by as much. Up to f/2.5 the table is sharp.
- The patent counts the stop as surface 1; surface 1 here is its surface 2.
- The focal length is not printed for this embodiment (9.11 mm by calculation).
- The table was read by an AI from the text of the patent and traced before it was taken.
