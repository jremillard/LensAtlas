# Folded telephoto camera lens for phones, 5 elements, 16 mm, f/2.7

- lens: US10534153B2/table-5
- source: US10534153B2
- example: Tables 5 and 6 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.0
- f_number: 2.7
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
- F-number 2.7 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.009 | 2.271 | 1.5891 / 61.25 |  |
| 2 | 18.115 | 1.547 | air |  |
| 3 | -5.167 | 0.562 | 1.6397 / 23.5288 | asphere |
| 4 | 6.968 | 0.162 | air | asphere |
| 5 | 4.666 | 1.082 | 1.534809 / 55.663857 | asphere |
| 6 | 52.645 | 0.121 | air | asphere |
| 7 | 28.168 | 1.851 | 1.6397 / 23.5288 | asphere |
| 8 | -5.062 | 0.101 | air | asphere |
| 9 | -5.098 | 0.291 | 1.534809 / 55.663857 | asphere |
| 10 | 15 | 4.115 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.16733 | filter or cover glass |
| 12 | infinity | 2.673 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.296 | 7.1296E-03 | -1.3791E-04 | -2.8926E-05 | 3.7349E-06 |
| 4 | 9.483 | -2.8741E-03 | 8.8769E-04 | -1.2786E-04 | 2.0275E-05 |
| 5 | -2.619 | -2.1504E-03 | -3.1621E-04 | -3.2758E-06 | -2.2831E-07 |
| 6 | 10.398 | 4.1139E-03 | -1.9087E-03 | 1.9639E-04 | -3.2249E-05 |
| 7 | -367.355 | -4.388E-03 | -7.7699E-04 | 1.8992E-04 | -6.8854E-06 |
| 8 | -10.13 | -6.5726E-03 | -5.8651E-04 | 1.3315E-04 | -2.0025E-05 |
| 9 | -10.587 | -7.8205E-03 | -1.1425E-03 | 2.7014E-04 | -4.0371E-05 |
| 10 | -9.745 | -5.0642E-03 | 3.6557E-04 | -9.7321E-05 | 1.7319E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the plastics K26R and EP6000 and gives their indices in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
