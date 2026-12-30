# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-5
- source: US12204076B2
- example: Example 5, in text.md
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
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: surface 17, plane.

| position | focal length | object distance | F-number | half field (deg) | d7 |
|---|---|---|---|---|---|
| 1 | 14 | infinity | 2.8 | 13 | 0.813 |
| 2 | not given | 1000 | not given | not given | 0.9337 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.75 | air |  |
| 2 | sphere | infinity | -0.75 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 3.618 | 1.4878 | 1.544 / 56.1 | element 1 |
| 5 | even asphere | -59.628 | 0.1219 | air |  |
| 6 | even asphere | 11.979 | 0.4773 | 1.632 / 23.3 | element 2 |
| 7 | even asphere | 4.374 | d7 | air |  |
| 8 | sphere | infinity | 2.4 | 1.516 / 64.1 | prism |
| 9 | sphere | infinity | -2.4 | mirror | element 3 |
| 10 | sphere | infinity | -2.1507 | air |  |
| 11 | even asphere | 5.178 | -0.4773 | 1.544 / 56.1 | element 4 |
| 12 | even asphere | -101.937 | -0.1496 | air |  |
| 13 | even asphere | -26.534 | -1.2293 | 1.632 / 23.3 | element 5 |
| 14 | even asphere | 58.901 | -0.9645 | air |  |
| 15 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 16 | sphere | infinity | -0.8287 | air | to the image |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.63077E-05 | 0 | 0 | 0 |
| 5 | 0 | 1.93942E-03 | -6.2848E-05 | 0 | 0 |
| 6 | 0 | 1.49766E-03 | 1.64055E-04 | -1.58262E-05 | 0 |
| 7 | 0 | 2.65386E-03 | 8.18076E-04 | -9.40594E-05 | 2.29745E-05 |
| 11 | 0 | 6.76209E-03 | 1.89354E-04 | -3.63715E-05 | 0 |
| 12 | 0 | 6.07998E-03 | 5.81915E-04 | -6.05979E-05 | 0 |
| 13 | 0 | 6.93739E-03 | 3.61496E-04 | 0 | 0 |
| 14 | 0 | 6.85996E-03 | -1.64325E-04 | 1.49222E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
