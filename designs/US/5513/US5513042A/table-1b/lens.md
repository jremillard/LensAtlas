# Camera lens with an inserted wide-angle converter, 24.7 mm f/8.2, f/8.2

- lens: US5513042A/table-1b
- source: US5513042A
- example: Table 1b in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 24.7
- f_number: 8.2
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Lens system with master lens system
and conversion lens". It has 6 elements and 3 aspheric surfaces. The focal length is 24.7 mm at
f/8.2, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d14 |
|---|---|---|---|---|---|
| 1 | 24.7 | infinity | 8.2 | 38.9 | 11.80113 |
| 2 | not given | 320.281 | not given | not given | 13.87178 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.033 | 1.976 | 1.734 / 51.05 | element 1 |
| 2 | 16.448 | 0.966 | air |  |
| 3 | -21.61 | 0.8 | 1.84666 / 23.78 | element 2 |
| 4 | 90.55 | 1.272 | air |  |
| 5 | 28.794 | 1.69 | 1.8045 / 39.64 | element 3 |
| 6 | -23.782 | 0.5 | air |  |
| 7 | infinity | 0.5 | air |  |
| 8 | infinity | 0.727 | air | stop |
| 9 | -29.014 | 1.225 | 1.883 / 40.8 | element 4 |
| 10 | -8.468 | 0.1 | air |  |
| 11 | -9.466 | 0.8 | 1.585 / 29.3 | element 5 |
| 12 | 251.752 | 3.291 | air | asphere |
| 13 | -6.208 | 2 | 1.49154 / 57.82 | element 6, asphere |
| 14 | -10.925 | d14 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 8393 | 1.893E-04 | -2.092E-04 | 4.119E-05 | -2.961E-06 |
| 13 | 0.2866 | -3.741E-04 | 1.574E-05 | -3.192E-07 | -9.25E-09 |
| 14 | -0.1169 | -2.243E-04 | 3.084E-06 | -7.35E-08 | -1.943E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Table 1b in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the near setting: the object is 350 mm in front of the film. For it the whole lens
  moves toward the object by 2.071 mm, as printed; the table gives 2.071 mm.
- The two lenses of table 1b stand in the space between surfaces 7 and 8 of the lens of table 1a and
  fill it exactly. The first diaphragm (surface 7) stays, the second one (surface 8) limits the
  light.
- The table was read by an AI from the text of the patent and traced before it was taken.
