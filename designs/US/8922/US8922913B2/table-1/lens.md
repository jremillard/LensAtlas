# Wide-angle wafer lens, 1.31 mm f/3.2, 91 degrees, example 1

- lens: US8922913B2/table-1
- source: US8922913B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.31
- f_number: 3.2
- half_field_deg: 45.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens by OmniVision from the patent "Five-aspheric-surface wafer-level lens
systems having wide viewing angle". Lenses of plastic are molded onto three glass plates, many at
once on a whole wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.517 / 63 | glass plate |
| 2 | infinity | 0.02 | 1.511 / 57 |  |
| 3 | 1.102 | 0.94 | air | asphere |
| 4 | 0.596 | 0.229 | 1.520 / 50 | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 0.3 | 1.517 / 63 | glass plate |
| 7 | infinity | 0 | air | aperture stop |
| 8 | infinity | 0.12 | 1.595 / 30 |  |
| 9 | 3.165 | 0.581 | air | asphere |
| 10 | 1.867 | 0.066 | 1.511 / 57 | asphere |
| 11 | infinity | 0 | air |  |
| 12 | infinity | 0.3 | 1.517 / 63 | glass plate |
| 13 | infinity | 0.129 | 1.511 / 57 |  |
| 14 | 8.882 | 0.363 | air | asphere |
| 15 | infinity | 0.4 | 1.517 / 63 | cover glass |
| 16 | infinity | 0.04 | air |  |

Materials are index / Abbe number: 1.517 is glass, the others are plastics.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.9867 | -1.68E-02 | -7.86E-02 | 1.63E-01 | -1.001E-01 | 0 |
| 4 | -0.2828 | -5.94E-02 | 4.21E-01 | -1.1849E+00 | 6.426E+00 | 0 |
| 9 | 0 | 8.856E-01 | -3.443E+00 | 8.47944E+01 | -3.575598E+02 | 0 |
| 10 | -11.0167 | -1.289E-01 | -4.469E-01 | 2.443E-01 | -9.895E-01 | 9.1E-03 |
| 14 | 9.1209 | 3.333E-01 | -9.361E-01 | 8.047E-01 | -4.406E-01 | 6.02E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.31 | mm | 0.006 | printed | head of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced in space with a stop of 0.3 mm, points at 0, 15 and 30 degrees are blurred over 0.3, 1.1,
  1.2 micrometers rms, so the aspheric terms are right.
- The table prints an object distance of 0.400. The lens is in focus for an object far away, so this
  is 0.4 m; the object is taken at infinity.
- Planes that touch have a thickness of zero, as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
