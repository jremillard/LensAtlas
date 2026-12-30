# Zoom lens, 11 elements, 3.01 to 69.068 mm, f/1.688 to 3.373

- lens: US6710933B2/example-4
- source: US6710933B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.01 to 69.068
- f_number: 1.688 to 3.373
- half_field_deg: 32.568 to 1.48
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 5 aspheric surfaces. The focal length is 3.01 to 69.068
mm at f/1.688 to 3.373, with a half field of 32.568 to 1.48 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.01 | 1.688 | 32.568 | 0.7 | 21.74 | 8.12 | 2 | 3.077639 |
| 2 | 28.046 | 2.45 | 3.65 | 16.949 | 5.491 | 2.055 | 8.065 | 3.051917 |
| 3 | 69.068 | 3.373 | 1.48 | 20.341 | 2.099 | 8.12 | 2 | 3.043815 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.65 | 0.8 | 1.80518 / 25.4 | element 1 |
| 2 | 20.21 | 5.05 | 1.58913 / 61.2 | element 2 |
| 3 | -234.89 | 0.15 | air |  |
| 4 | 18.83 | 2.75 | 1.60311 / 60.7 | element 3 |
| 5 | 50.63 | d5 | air |  |
| 6 | 50.63 | 0.6 | 1.805 / 39.6 | element 4 |
| 7 | 4.37 | 2.71 | air |  |
| 8 | -8.55 | 0.8 | 1.60602 / 57.8 | element 5, asphere |
| 9 | 5.48 | 2.2 | 1.80518 / 25.5 | element 6 |
| 10 | 72.19 | d10 | air |  |
| 11 | 8.11 | 3.7 | 1.60602 / 57.8 | element 7, asphere |
| 12 | -13.22 | 0.6 | 1.58387 / 30.1 | element 8 |
| 13 | 42.4 | d13 | air | asphere |
| 14 | 6.9 | 0.6 | 1.58387 / 30.1 | element 9, asphere |
| 15 | 3.89 | 2.7 | 1.49178 / 57.2 | element 10 |
| 16 | 100.22 | d16 | air | asphere |
| 17 | infinity | 2.8 | 1.51633 / 64.1 | element 11 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -11.8458 | -2.22011E-03 | 1.32305E-04 | -1.26272E-05 | 5.3808E-07 |
| 11 | 0.72114 | -1.2199E-04 | 3.28842E-07 | 3.36737E-07 | -1.10588E-08 |
| 13 | 30.05691 | 4.72068E-04 | 1.40761E-05 | 8.39921E-07 | -7.60437E-09 |
| 14 | -0.04235 | 8.017E-05 | 3.49848E-05 | 4.26612E-07 | -4.73729E-08 |
| 16 | 263.254 | 4.07337E-04 | 8.48037E-05 | -6.68023E-07 | -1.49323E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.01 | mm | 0.012 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 28.046 | mm | 0.112 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 69.068 | mm | 0.276 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of spaces calls the space before the fourth lens group th12; it is the space marked
  "variable" in the lens table.
- The three values of th10 are too small by 1.000 mm (printed 20.74, 4.491, 1.099). With 1 mm more
  the printed focal lengths follow within 0.1 % and the image stays in place at all three positions;
  as printed they are 3 to 11 % off. In example 1 the sum th5 + th10 is 22.44, here it is printed as
  21.44.
- The table of aspheric terms gives surface 12, but the mark * in the lens table stands at surface
  13. With the terms at surface 13 the light focuses at all positions; at surface 12 it does not.
- The place of the stop is not given in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
