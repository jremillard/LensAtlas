# Zoom lens, 8 elements, 1 to 1.893 mm, f/4

- lens: US4469412A/example-3
- source: US4469412A
- example: Example 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.893
- f_number: 4
- half_field_deg: 31 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide angle zoom lens". It has 8 elements and
1 aspheric surface. The focal length is 1 to 1.893 mm at f/4, with a half field of 31 to 17.6
degrees. The table gives 3 positions.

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

| position | focal length | half field (deg) | d6 | d16 |
|---|---|---|---|---|
| 1 | 1 | 31 | 1.184 | 1.089505 |
| 2 | 1.393 | not given | 0.497 | 1.307624 |
| 3 | 1.893 | 17.6 | 0.036 | 1.583584 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.734 | 0.069 | 1.6223 / 53.2 | element 1 |
| 2 | 0.655 | 0.203 | air |  |
| 3 | 1.934 | 0.078 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 1.786 | 0.003 | air |  |
| 5 | 0.922 | 0.092 | 1.68893 / 31.1 | element 3 |
| 6 | 1.636 | d6 | air |  |
| 7 | 1.292 | 0.076 | 1.6968 / 55.5 | element 4 |
| 8 | -6.777 | 0.003 | air |  |
| 9 | 0.655 | 0.073 | 1.60311 / 60.7 | element 5 |
| 10 | 1.249 | 0.095 | air |  |
| 11 | 0.636 | 0.078 | 1.51633 / 64.1 | element 6 |
| 12 | 1.989 | 0.038 | air |  |
| 13 | 7.967 | 0.069 | 1.80518 / 25.4 | element 7 |
| 14 | 0.456 | 0.188 | air |  |
| 15 | 8.7 | 0.058 | 1.72825 / 28.5 | element 8 |
| 16 | -1.482 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.33E-01 | -4.69E-02 | 1.7E+00 | -2.49E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 1.393 | mm | 0.00557 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 1.893 | mm | 0.00757 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are up to 0.6 % smaller than the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
