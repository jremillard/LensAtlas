# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-6
- source: US12204076B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: surface 15, plane.

| position | focal length | object distance | F-number | half field (deg) | d5 |
|---|---|---|---|---|---|
| 1 | 14 | infinity | 2.8 | 13 | 0.8101 |
| 2 | not given | 1000 | not given | not given | 0.9353 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 3.432 | 1.4878 | 1.544 / 56.1 | element 1 |
| 2 | even asphere | -427.795 | 0.1249 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 9.016 | 0.4773 | 1.632 / 23.3 | element 2 |
| 5 | even asphere | 3.744 | d5 | air |  |
| 6 | sphere | infinity | 2.4 | 1.516 / 64.1 | prism |
| 7 | sphere | infinity | -2.4 | mirror | element 3 |
| 8 | sphere | infinity | -1.8069 | air |  |
| 9 | even asphere | 7.617 | -0.4773 | 1.544 / 56.1 | element 4 |
| 10 | even asphere | -19.736 | -0.2735 | air |  |
| 11 | even asphere | -19.527 | -1.2163 | 1.632 / 23.3 | element 5 |
| 12 | even asphere | 442.388 | -1.0074 | air |  |
| 13 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 14 | sphere | infinity | -1.0185 | air | to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.44067E-04 | 0 | 0 | 0 |
| 2 | 0 | 1.89869E-03 | -7.0258E-05 | 0 | 0 |
| 4 | 0 | 1.59436E-03 | 1.21991E-04 | -1.96237E-05 | 0 |
| 5 | 0 | 3.13985E-03 | 1.08838E-03 | -1.76427E-04 | 4.61768E-05 |
| 9 | 0 | 8.0046E-03 | 7.61401E-05 | -6.72293E-05 | 0 |
| 10 | 0 | 5.50266E-03 | 6.81569E-04 | -8.35284E-05 | 0 |
| 11 | 0 | 4.86978E-03 | 5.07665E-04 | 0 | 0 |
| 12 | 0 | 6.31481E-03 | -1.61244E-04 | 1.96753E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
