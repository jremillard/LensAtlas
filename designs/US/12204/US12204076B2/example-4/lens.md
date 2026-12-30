# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-4
- source: US12204076B2
- example: Example 4, in text.md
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

| position | focal length | object distance | F-number | half field (deg) | d7 |
|---|---|---|---|---|---|
| 1 | 14 | infinity | 2.8 | 13 | 1.058 |
| 2 | not given | 1000 | not given | not given | 1.2608 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.95 | air |  |
| 2 | sphere | infinity | -0.95 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 3.546 | 1.2116 | 1.544 / 56.1 | element 1 |
| 5 | even asphere | 34.706 | 0.1 | air |  |
| 6 | even asphere | 4.185 | 0.3304 | 1.632 / 23.3 | element 2 |
| 7 | even asphere | 2.57 | d7 | air |  |
| 8 | sphere | infinity | 2.6 | air |  |
| 9 | sphere | infinity | -2.6 | mirror | element 3 |
| 10 | sphere | infinity | -1.1685 | air |  |
| 11 | even asphere | -6.125 | -0.8 | 1.544 / 56.1 | element 4 |
| 12 | even asphere | -3.838 | -0.605 | air |  |
| 13 | even asphere | -6.139 | -1.2406 | 1.632 / 23.3 | element 5 |
| 14 | even asphere | -7.239 | -0.2353 | air |  |
| 15 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 16 | sphere | infinity | -1.4007 | air | to the image |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0.54385086 | -8.97071E-04 | -9.60216E-04 | 2.3645E-04 | -3.98644E-05 | 1.86235E-06 | 0 |
| 5 | 0 | 1.91639E-03 | -4.30535E-04 | 2.98399E-05 | 1.79192E-05 | -5.17362E-06 | 4.6395E-07 |
| 6 | 0 | -4.17807E-03 | 1.73786E-04 | 8.87137E-06 | 0 | 0 | 0 |
| 7 | 0 | -5.31055E-03 | -9.65246E-04 | 5.62061E-04 | -1.21186E-04 | 8.07452E-06 | 0 |
| 11 | 0 | 3.50794E-03 | 3.67081E-04 | -3.26907E-05 | 1.51614E-07 | 0 | 0 |
| 12 | 0 | 4.52217E-03 | 3.9648E-04 | -1.67156E-05 | 0 | 0 | 0 |
| 13 | 0 | 5.45284E-03 | -2.82832E-04 | 3.06431E-05 | 0 | 0 | 0 |
| 14 | 0 | 7.8053E-03 | -2.50679E-04 | 1.58616E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
