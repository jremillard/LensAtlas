# Zoom lens, 11 elements, 3.01 to 68.915 mm, f/1.688 to 3.355

- lens: US6710933B2/example-2
- source: US6710933B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.01 to 68.915
- f_number: 1.688 to 3.355
- half_field_deg: 32.568 to 1.48
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 5 aspheric surfaces. The focal length is 3.01 to 68.915
mm at f/1.688 to 3.355, with a half field of 32.568 to 1.48 degrees. The table gives 3 positions.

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
| 1 | 3.01 | 1.688 | 32.568 | 0.7 | 21.74 | 8.12 | 2 | 3.535935 |
| 2 | 25.627 | 2.49 | 4.03 | 16.925 | 5.515 | 2.629 | 7.491 | 3.537313 |
| 3 | 68.915 | 3.355 | 1.48 | 20.316 | 2.124 | 8.12 | 2 | 3.555943 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.45 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 20.52 | 5.1 | 1.58913 / 61.2 | element 2 |
| 3 | -183.44 | 0.15 | air |  |
| 4 | 18.54 | 2.7 | 1.60311 / 60.7 | element 3 |
| 5 | 46.73 | d5 | air |  |
| 6 | 46.73 | 0.6 | 1.805 / 39.6 | element 4 |
| 7 | 4.34 | 2.75 | air |  |
| 8 | -8.67 | 1 | 1.60602 / 57.8 | element 5, asphere |
| 9 | 5.5 | 2.3 | 1.80518 / 25.5 | element 6 |
| 10 | 65.8 | d10 | air |  |
| 11 | 7.74 | 4 | 1.5145 / 63.5 | element 7, asphere |
| 12 | -8.86 | 0.3 | air | asphere |
| 13 | -16.83 | 0.6 | 1.58387 / 30.1 | element 8 |
| 14 | 19.85 | d14 | air |  |
| 15 | 16.72 | 2.8 | 1.54324 / 53.1 | element 9, asphere |
| 16 | -4.9 | 0.7 | 1.58387 / 30.1 | element 10 |
| 17 | -13.59 | d17 | air | asphere |
| 18 | infinity | 2.8 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -11.7995 | -2.20951E-03 | 1.33194E-04 | -1.25908E-05 | 5.36379E-07 |
| 11 | 0.17661 | -2.65165E-04 | 6.26544E-07 | 1.06422E-07 | 1.35942E-10 |
| 12 | 0.1056 | 6.235E-04 | 4.29405E-06 | 6.88052E-08 | 2.80861E-10 |
| 15 | -30.3169 | 5.2127E-04 | -9.10874E-06 | -8.92635E-07 | 3.69895E-08 |
| 17 | 0.12809 | -1.23533E-04 | 2.35203E-05 | -2.46202E-06 | 9.65532E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.01 | mm | 0.012 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 25.627 | mm | 0.103 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 68.915 | mm | 0.276 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of spaces calls the space before the fourth lens group th12; it is the space marked
  "variable" in the lens table.
- The three values of th10 are too small by 1.000 mm (printed 20.74, 4.515, 1.124). With 1 mm more
  the printed focal lengths follow within 0.1 % and the image stays in place at all three positions;
  as printed they are 3 to 11 % off. In example 1 the sum th5 + th10 is 22.44, here it is printed as
  21.44.
- The place of the stop is not given in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
