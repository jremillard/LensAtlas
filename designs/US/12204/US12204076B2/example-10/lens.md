# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-10
- source: US12204076B2
- example: Example 10, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14
- f_number: 2.8
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on folded telephoto lenses for telephones. It
has 5 elements and 8 aspheric surfaces. The focal length is 14 mm at f/2.8, with a half field of 13
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: surface 17, plane.

| position | focal length | object distance | F-number | half field (deg) | d16 |
|---|---|---|---|---|---|
| 1 | 14 | infinity | 2.8 | 13 | -0.9992 |
| 2 | not given | 1000 | not given | not given | -1.1938 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.69 | air |  |
| 2 | sphere | infinity | -0.69 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 4.277 | 1.2058 | 1.544 / 56.1 | element 1 |
| 5 | even asphere | -27.57 | 0.2 | air |  |
| 6 | even asphere | 13.055 | 0.45 | 1.632 / 23.3 | element 2 |
| 7 | even asphere | 4.815 | 0.6684 | air |  |
| 8 | sphere | infinity | 2.6 | air |  |
| 9 | sphere | infinity | -2.6 | mirror | element 3 |
| 10 | sphere | infinity | -0.75 | air |  |
| 11 | even asphere | 28.651 | -0.55 | 1.544 / 56.1 | element 4 |
| 12 | even asphere | -10.973 | -0.8447 | air |  |
| 13 | even asphere | -4.812 | -1.3 | 1.632 / 23.3 | element 5 |
| 14 | even asphere | -5.215 | -0.8403 | air |  |
| 15 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 16 | sphere | infinity | d16 | air | to the image |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 1.17051019 | -8.658E-04 | -6.879E-04 | 1.88217E-04 | -3.48494E-05 | 2.00098E-06 | 0 |
| 5 | 0 | 2.95689E-03 | -2.62826E-04 | -1.54736E-05 | 1.50074E-05 | -3.12495E-06 | 2.81509E-07 |
| 6 | 0 | -2.95054E-03 | 2.89846E-04 | -6.59856E-06 | 0 | 0 | 0 |
| 7 | 0 | -3.78752E-03 | -3.68603E-04 | 4.42156E-04 | -9.03606E-05 | 6.61024E-06 | 0 |
| 11 | 0 | 1.25192E-02 | 4.2279E-04 | 4.19747E-05 | 0 | 0 | 0 |
| 12 | 0 | 1.05552E-02 | 3.05385E-04 | -2.00649E-05 | 0 | 0 | 0 |
| 13 | 0 | 3.96238E-03 | -1.352E-04 | 3.91503E-06 | 0 | 0 | 0 |
| 14 | 0 | 5.72695E-03 | -3.44193E-04 | 8.76331E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
