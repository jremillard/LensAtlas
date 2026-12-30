# Folded telephoto camera lens for phones, 4 elements, 13.8 mm, f/2.76

- lens: US10534153B2/table-1
- source: US10534153B2
- example: Tables 1 and 2 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.8
- f_number: 2.76
- wavelength_um: 0.5876
- reading: AI

## Description

A long lens for the folded second camera of a phone by Corephotonics, with 4 lenses. The prism in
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
- F-number 2.76 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.93.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.018 | 3.122 | 1.534809 / 55.663857 | asphere |
| 2 | -8.544 | 0.427 | air | asphere |
| 3 | -11.602 | 0.383 | 1.6397 / 23.5288 | asphere |
| 4 | 4.252 | 0.668 | air | asphere |
| 5 | 12.41 | 3.072 | 1.6397 / 23.5288 | asphere |
| 6 | -9.884 | 0.565 | air | asphere |
| 7 | -5.08 | 0.434 | 1.534809 / 55.663857 | asphere |
| 8 | -57.279 | 4.429 | air | asphere |
| 9 | infinity | 0.21 | 1.5168 / 64.16733 | filter or cover glass |
| 10 | infinity | 0.289 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.918 | 1.0982E-03 | -5.69E-05 | 3.0019E-06 | -3.0442E-07 | -2.0532E-07 | 2.1748E-08 | -2.5134E-09 |
| 2 | -13.319 | 1.4662E-03 | -6.8269E-04 | 3.6775E-05 | 1.2874E-07 | -1.5311E-06 | 1.6528E-07 | 0 |
| 3 | -68.256 | -4.4641E-03 | 2.3303E-03 | -6.0231E-04 | 5.0714E-05 | 2.4477E-06 | -3.4785E-07 | -1.2814E-08 |
| 4 | 0.035 | -4.6819E-03 | 2.7039E-03 | -4.9103E-04 | -6.196E-05 | 4.4187E-05 | -5.1739E-06 | 0 |
| 5 | 9.316 | -8.9765E-04 | 2.5621E-04 | -1.2915E-04 | -5.1021E-06 | 9.6811E-06 | -1.242E-06 | 0 |
| 6 | -50.842 | -2.6288E-03 | 8.0824E-04 | -4.4175E-05 | -1.8619E-05 | -1.262E-05 | 4.5041E-06 | 0 |
| 7 | -30.682 | -4.3474E-02 | 8.7969E-03 | -7.726E-04 | -2.7259E-04 | 1.8367E-05 | 9.9215E-06 | 0 |
| 8 | -207.271 | -1.9365E-02 | 1.5956E-03 | 3.4614E-04 | -1.1796E-04 | -1.379E-05 | 5.948E-06 | -2.5281E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.8 | mm | 0.0552 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the plastics K26R and EP6000 and gives their indices in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
