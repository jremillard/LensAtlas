# Zoom lens, 11 elements, 3.01 to 69.075 mm, f/1.688 to 3.378

- lens: US6710933B2/example-1
- source: US6710933B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.01 to 69.075
- f_number: 1.688 to 3.378
- half_field_deg: 32.568 to 1.477
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 5 aspheric surfaces. The focal length is 3.01 to 69.075
mm at f/1.688 to 3.378, with a half field of 32.568 to 1.477 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.01 | 1.688 | 32.568 | 0.7 | 21.74 | 8.12 | 2 | 3.795235 |
| 2 | 27.036 | 2.551 | 3.807 | 16.949 | 5.491 | 2.49 | 7.63 | 3.802223 |
| 3 | 69.075 | 3.378 | 1.477 | 20.341 | 2.099 | 8.12 | 2 | 3.846249 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.31 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 20.08 | 5.05 | 1.58913 / 61.2 | element 2 |
| 3 | -277.05 | 0.15 | air |  |
| 4 | 18.82 | 2.75 | 1.60311 / 60.7 | element 3 |
| 5 | 51.75 | d5 | air |  |
| 6 | 51.75 | 0.6 | 1.805 / 39.6 | element 4 |
| 7 | 4.37 | 2.71 | air |  |
| 8 | -8.59 | 0.8 | 1.60602 / 57.8 | element 5, asphere |
| 9 | 5.51 | 2.2 | 1.80518 / 25.5 | element 6 |
| 10 | 71.99 | d10 | air |  |
| 11 | 8.42 | 3.7 | 1.60602 / 57.8 | element 7, asphere |
| 12 | -10.17 | 0.2 | air | asphere |
| 13 | -15.57 | 0.6 | 1.58387 / 30.1 | element 8 |
| 14 | 15.57 | d14 | air |  |
| 15 | 9.6 | 0.6 | 1.58387 / 30.1 | element 9, asphere |
| 16 | 4.64 | 2.7 | 1.49178 / 57.2 | element 10 |
| 17 | -18.52 | d17 | air | asphere |
| 18 | infinity | 2.8 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -11.7995 | -2.20951E-03 | 1.33194E-04 | -1.25908E-05 | 5.36379E-07 |
| 11 | 0.66449 | -3.12933E-04 | -2.19407E-06 | 2.99348E-07 | -5.45227E-09 |
| 12 | 0.68418 | 4.94313E-04 | 2.82004E-06 | 4.37043E-07 | -8.94886E-09 |
| 15 | -0.87201 | 4.78208E-05 | -8.02361E-06 | 2.23438E-06 | -1.34988E-07 |
| 17 | -66.1994 | -1.16522E-03 | 6.85576E-05 | -9.23566E-07 | -1.35439E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.01 | mm | 0.012 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 27.036 | mm | 0.108 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 69.075 | mm | 0.276 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of spaces calls the space before the fourth lens group th12; it is the space marked
  "variable" in the lens table.
- The place of the stop is not given in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
