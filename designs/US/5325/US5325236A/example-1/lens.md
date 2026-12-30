# Zoom lens, 14 elements, 14.4 to 19.07 mm, f/2.8

- lens: US5325236A/example-1
- source: US5325236A
- example: Example 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.4 to 19.07
- f_number: 2.8
- half_field_deg: 56.35 to 48.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultra-wide-angle type zoom lens". It has 14
elements and 2 aspheric surfaces. The focal length is 14.4 to 19.07 mm at f/2.8, with a half field
of 56.35 to 48.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d25 |
|---|---|---|---|---|---|---|
| 1 | 14.4 | 2.8 | 56.35 | 1 | 10.5 | 41.27833 |
| 2 | 16.66 | 2.8 | not given | 2.99 | 4.61 | 45.17481 |
| 3 | 19.07 | 2.8 | 48.6 | 3.44 | 0.26 | 49.08154 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.624 | 3.1 | 1.6968 / 55.5 | element 1 |
| 2 | 27.052 | 11.13 | air |  |
| 3 | 83.794 | 8.19 | 1.60311 / 60.7 | element 2, asphere |
| 4 | 120.653 | d4 | air |  |
| 5 | 74.716 | 1.3 | 1.6968 / 55.5 | element 3 |
| 6 | 16.727 | 10.28 | air |  |
| 7 | -54.927 | 1.27 | 1.6968 / 55.5 | element 4 |
| 8 | 30.725 | 5.9 | 1.64769 / 33.8 | element 5 |
| 9 | -344.99 | 0.2 | air |  |
| 10 | 36.552 | 1.9 | 1.7725 / 49.6 | element 6 |
| 11 | 56.139 | d11 | air |  |
| 12 | 40.595 | 9.47 | 1.56732 / 42.8 | element 7 |
| 13 | -12.653 | 1.42 | 1.804 / 46.6 | element 8 |
| 14 | -17.037 | 1.77 | air |  |
| 15 | -13.988 | 0.9 | 1.804 / 46.6 | element 9 |
| 16 | -35.334 | 0.9 | air |  |
| 17 | infinity | 0.9 | air |  |
| 18 | 62.79 | 9.6 | 1.65426 / 31.4 | element 10 |
| 19 | -9.55 | 2.27 | 1.64769 / 33.8 | element 11 |
| 20 | 257.362 | 0.76 | air |  |
| 21 | -73.462 | 0.78 | 1.84666 / 23.9 | element 12 |
| 22 | 27.787 | 5.36 | 1.51633 / 64.1 | element 13 |
| 23 | -15.393 | 0.1 | air | asphere |
| 24 | 130.763 | 1.98 | 1.7725 / 49.6 | element 14 |
| 25 | -99.43 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.2297E-05 | -6.00163E-10 | -9.79776E-12 | 1.89956E-14 |
| 23 | 0 | 1.08433E-05 | -2.77037E-08 | 2.87016E-10 | -1.85195E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4 | mm | 0.0576 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 16.66 | mm | 0.0666 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 19.07 | mm | 0.0763 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- B of surface 23 is printed as "1.08433 x 10^=5". Used here: 10^-5.
- The table was read by an AI from the text of the patent and traced before it was taken.
