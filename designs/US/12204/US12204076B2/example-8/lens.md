# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-8
- source: US12204076B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere, conic, mirror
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: surface 15, plane.

| position | focal length | object distance | F-number | half field (deg) | d14 |
|---|---|---|---|---|---|
| 1 | 14 | infinity | 2.8 | 13 | -0.8218 |
| 2 | not given | 1000 | not given | not given | -1.0159 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | 3.522 | 1.4878 | 1.544 / 56.1 | element 1 |
| 2 | even asphere | -71.013 | 0.194 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 10.256 | 0.4773 | 1.632 / 23.3 | element 2 |
| 5 | even asphere | 3.971 | 0.7409 | air |  |
| 6 | sphere | infinity | 2.4 | 1.516 / 64.1 | prism |
| 7 | sphere | infinity | -2.4 | mirror | element 3 |
| 8 | sphere | infinity | -1.5751 | air |  |
| 9 | even asphere | 8.434 | -0.4773 | 1.544 / 56.1 | element 4 |
| 10 | even asphere | -14.716 | -0.494 | air |  |
| 11 | even asphere | -28.49 | -1.4485 | 1.632 / 23.3 | element 5 |
| 12 | even asphere | 56.728 | -0.9833 | air |  |
| 13 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 14 | sphere | infinity | d14 | air | to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.00517598 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1.81178E-03 | -5.54784E-05 | 0 | 0 |
| 4 | 0 | -2.69337E-05 | 3.33931E-04 | -2.58978E-05 | 0 |
| 5 | 0 | 1.36407E-03 | 9.8787E-04 | -8.43651E-05 | 2.77159E-05 |
| 9 | 0 | 1.33108E-02 | -1.79246E-05 | -3.95551E-05 | 0 |
| 10 | 0 | 9.73642E-03 | 5.6586E-04 | -4.7238E-05 | 0 |
| 11 | 0 | 2.69371E-03 | 8.57758E-04 | 0 | 0 |
| 12 | 0 | 4.467E-03 | 1.34739E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
