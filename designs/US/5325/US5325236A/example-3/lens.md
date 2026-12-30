# Zoom lens, 14 elements, 16 to 21.19 mm, f/3.5

- lens: US5325236A/example-3
- source: US5325236A
- example: Example 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 21.19
- f_number: 3.5
- half_field_deg: 53.5 to 45.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Ultra-wide-angle type zoom lens". It has 14
elements and 2 aspheric surfaces. The focal length is 16 to 21.19 mm at f/3.5, with a half field of
53.5 to 45.6 degrees. The table gives 3 positions.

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
| 1 | 16 | 3.5 | 53.5 | 1 | 10.5 | 42.40255 |
| 2 | 18.52 | 3.5 | not given | 2.77 | 4.63 | 46.49949 |
| 3 | 21.19 | 3.5 | 45.6 | 3 | 0.3 | 50.59899 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.552 | 3.1 | 1.6968 / 55.5 | element 1 |
| 2 | 26.75 | 10.78 | air |  |
| 3 | 82.495 | 8.08 | 1.60311 / 60.7 | element 2, asphere |
| 4 | 127.24 | d4 | air |  |
| 5 | 68.251 | 1.3 | 1.6968 / 55.5 | element 3 |
| 6 | 16.227 | 10.58 | air |  |
| 7 | -55.389 | 1.9 | 1.6968 / 55.5 | element 4 |
| 8 | 39.316 | 4.58 | 1.64769 / 33.8 | element 5 |
| 9 | -234.308 | 0.2 | air |  |
| 10 | 34.477 | 1.92 | 1.7725 / 49.6 | element 6 |
| 11 | 56.139 | d11 | air |  |
| 12 | 39.553 | 9.53 | 1.56732 / 42.8 | element 7 |
| 13 | -12.847 | 2.06 | 1.804 / 46.6 | element 8 |
| 14 | -16.882 | 1.57 | air |  |
| 15 | -14.071 | 0.9 | 1.804 / 46.6 | element 9 |
| 16 | -34.056 | 0.9 | air |  |
| 17 | infinity | 0.9 | air |  |
| 18 | 62.516 | 9.52 | 1.65426 / 31.4 | element 10 |
| 19 | -8.425 | 2.1 | 1.64769 / 33.8 | element 11 |
| 20 | 234.408 | 0.74 | air |  |
| 21 | -72.124 | 0.67 | 1.84666 / 23.9 | element 12 |
| 22 | 26.741 | 5.17 | 1.51633 / 64.1 | element 13 |
| 23 | -15.383 | 0.1 | air | asphere |
| 24 | 133.778 | 2.72 | 1.7725 / 49.6 | element 14 |
| 25 | -158.302 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.18772E-05 | -6.47961E-10 | -9.03683E-12 | 1.90819E-14 |
| 23 | 0 | 1.00309E-05 | 5.01593E-09 | 3.07479E-10 | 2.97895E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 18.52 | mm | 0.0741 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 21.19 | mm | 0.0848 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 14 is printed as 16.882, without a minus sign. Used here: -16.882, as in the
  other examples; the three printed focal lengths prove it.
- C of surface 3 is printed as -6.47961 x 10^-5. Used here: 10^-10, as in the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
