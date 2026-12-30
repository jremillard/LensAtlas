# Folded telephoto camera lens for phones, 5 elements, 7.97 mm, f/2.2

- lens: US10534153B2/table-7
- source: US10534153B2
- example: Tables 7 and 8 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.97
- f_number: 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A long lens for the folded second camera of a phone by Corephotonics, with 5 lenses. The prism in
front that folds the light is not in the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.93.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.271 | 1.127 | 1.67 / 54.96 | asphere |
| 2 | 11.822 | 0.06 | air | asphere |
| 3 | 14.756 | 0.27 | 1.64 / 23.52 | asphere |
| 4 | 2.728 | 0.974 | air | asphere |
| 5 | 3.713 | 0.416 | 1.64 / 23.52 | asphere |
| 6 | 3.524 | 0.764 | air | asphere |
| 7 | -5.301 | 0.338 | 1.64 / 23.52 | asphere |
| 8 | -4.321 | 0.212 | air | asphere |
| 9 | 4.327 | 0.352 | 1.53 / 55.66 | asphere |
| 10 | 3.771 | 2.656 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.16 | filter or cover glass |
| 12 | infinity | 0.401 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.979e-07 | 4.421E-05 | -2.009E-04 | -1.152E-04 | -6.051E-10 | 0 | 0 | 0 |
| 2 | 2.41 | 6.027E-03 | -1.244E-03 | -5.38E-08 | 0 | 0 | 0 | 0 |
| 3 | 13.805 | 2E-02 | 7.012E-04 | -1.081E-03 | -6.297E-08 | 0 | 0 | 0 |
| 4 | 0.002902 | 2.4E-02 | 1.1E-02 | 4.241E-04 | -9.114E-08 | 0 | 0 | 0 |
| 5 | -2.868 | -2.2E-02 | 8.939E-03 | 2.2E-03 | -1.002E-06 | 0 | 0 | 0 |
| 6 | -8.486 | -1.2E-02 | 6.756E-03 | -2.299E-03 | 1.314E-03 | 1.758E-04 | -1.03E-05 | 0 |
| 7 | 2.743 | -1.7E-02 | 5.3E-02 | -4.4E-02 | 7.968E-03 | -1.599E-03 | 6.117E-04 | 7.436E-09 |
| 8 | 2.578 | -8.6E-02 | 1.59E-01 | -1.17E-01 | 4.1E-02 | -9.09E-03 | 1.28E-03 | 2.793E-07 |
| 9 | -9.755 | -2.52E-01 | 1.82E-01 | -8.4E-02 | 1.6E-02 | -6.759E-04 | -1.94E-06 | 0 |
| 10 | -6.534 | -1.75E-01 | 9.5E-02 | -4E-02 | 8.597E-03 | -7.751E-04 | -8.16E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.97 | mm | 0.0319 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
