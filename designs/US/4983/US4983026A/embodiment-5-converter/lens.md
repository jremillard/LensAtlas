# Camera lens, 7 elements, 68 mm, f/5

- lens: US4983026A/embodiment-5-converter
- source: US4983026A
- example: Table 5 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68
- f_number: 5
- half_field_deg: 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 7 elements and 2 aspheric surfaces. The focal length is 68 mm at f/5, with a half
field of 17.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.965 | 4.5 | 1.6968 / 56.47 | element 1 |
| 2 | 24.785 | 1.8 | air |  |
| 3 | -35.651 | 1.2 | 1.64769 / 33.88 | element 2 |
| 4 | 11.098 | 1.1 | air |  |
| 5 | 19.423 | 4 | 1.7725 / 49.77 | element 3 |
| 6 | -19.423 | 0.15 | air |  |
| 7 | -28.159 | 1.3 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -91.526 | 1.3 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | -3334.333 | 1.9 | 1.584 / 31 | element 5, asphere |
| 11 | -18.682 | 1 | air |  |
| 12 | -14.322 | 2.43 | 1.5927 / 35.29 | element 6 |
| 13 | -6.557 | 1.22 | 1.85 / 40.04 | element 7 |
| 14 | -38.379 | 36.965 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.2491E-05 | -4.2177E-08 | 1.1229E-08 | 4.4337E-13 | -8.5153E-17 |
| 10 | 0 | 1.2975E-04 | 1.6095E-06 | 2.7366E-08 | -2.3507E-12 | -4.3704E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68 | mm | 0.272 | printed | Table 5 in text.md |
| bf | paraxial focus from the last surface |  | 36.965 | mm | 0.408 | printed | Table 5 in text.md |
| ratio | power of the first converter lens divided by that of the whole converter |  | -1.24 |  | 0.006 | printed | values below Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7: this patent prints C (A6) = 0.42177 x 10^-7, US5086355A prints -0.42177 x 10^-7 for the
  same lens. The minus sign is taken: with it the image is sharper over the whole field in the
  master lens alone. The focal lengths do not depend on it.
- Surface 10: both patents print D (A8) = -2.7366 x 10^-8. The minus sign is taken as a misprint:
  with plus (and the sign above) the blur on the axis falls from 0.30 to 0.02 mm and at the edge of
  the field from 0.40 to 0.03 mm.
- The master lens group with the rear conversion lens group behind the stop, the long focal length
  of the camera. The master lens group alone is embodiment-5.
- The back focal length is that of 20 °C in Table 8. It counts from the last row of this table.
- The index of element 4 is missing in the second list; it is taken from the list of the master lens
  (1.49140).
- US5086355A prints the same tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
