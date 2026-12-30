# Zoom lens, 11 elements, 1 to 9.68 mm, f/1.66 to 2.57

- lens: US6344932B1/example-4
- source: US6344932B1
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.68
- f_number: 1.66 to 2.57
- half_field_deg: 27.8 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 1 to 9.68 mm at f/1.66 to
2.57, with a half field of 27.8 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 27.8 | 0.14 | 2.7 | 1.32 | 0.61 | 0.5229301 |
| 2 | 5.59 | not given | not given | 2.07 | 0.77 | 0.68 | 1.25 | 0.515889 |
| 3 | 9.68 | 2.57 | 3.1 | 2.44 | 0.4 | 1.48 | 0.45 | 0.4965237 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.55 | 0.22 | 1.84666 / 23.8 | element 1 |
| 2 | 3.593 | 1.02 | 1.696797 / 55.5 | element 2 |
| 3 | -47.403 | 0.05 | air |  |
| 4 | 3.292 | 0.69 | 1.696797 / 55.5 | element 3 |
| 5 | 9.151 | d5 | air |  |
| 6 | 7.122 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1.041 | 0.46 | air |  |
| 8 | -1.33 | 0.14 | 1.719995 / 50.2 | element 5 |
| 9 | 1.33 | 0.48 | 1.84666 / 23.8 | element 6 |
| 10 | -13.019 | d10 | air |  |
| 11 | infinity | 0.22 | air | stop |
| 12 | 1.381 | 0.89 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -5.439 | 0.04 | air | asphere |
| 14 | 2.136 | 0.15 | 1.84666 / 23.8 | element 8 |
| 15 | 1.264 | d15 | air |  |
| 16 | 2.258 | 0.75 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -1.731 | 0.14 | 1.84666 / 23.8 | element 10 |
| 18 | -3.6 | d18 | air |  |
| 19 | infinity | 0.82 | 1.51633 / 64.1 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -1.85765 | 3.10022E-02 | 6.10846E-03 | -4.45233E-03 | 2.12846E-03 | 0 |
| 13 | -1.22354 | 5.47986E-03 | 1.45803E-02 | -6.35403E-03 | 1.67104E-03 | 0 |
| 16 | -11.1112 | 1.00294E-01 | -6.56495E-02 | -3.10781E-02 | 1.16172E-01 | -7.39088E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.12 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 5.59 | mm | 0.12 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 9.68 | mm | 0.12 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints R13 = 5.439. The minus sign is lost: with -5.439 the printed focal lengths follow
  and the light comes to a focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
