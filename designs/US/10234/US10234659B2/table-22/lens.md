# Folded telephoto lens for a phone, 4 elements, 14 mm, f/3

- lens: US10234659B2/table-22
- source: US10234659B2
- example: Table 22, in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- f_number: 3
- half_field_deg: 10.2
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with four
refractive lenses". It has 4 elements with 7 aspheric surfaces. The focal length is 14 mm at f/3,
with a half field of 10.2 degrees. A prism bends the light by 90 degrees between the first lens and
the others. The path is drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5231 | air | stop |
| 2 | 5.22 | 0.804 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.475 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.475 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.05 | air |  |
| 6 | 5.695 | 0.564 | 1.651 / 21.5 | asphere |
| 7 | 3.07 | 2.464 | air | asphere |
| 8 | 3.076 | 1.499 | 1.545 / 55.9 | asphere |
| 9 | 3.562 | 1.489 | air | asphere |
| 10 | -12.607 | 0.762 | 1.545 / 55.9 | asphere |
| 11 | -26.135 | 2.766 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 13 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.745195E-05 | 4.097874E-06 | 0 | 0 | 0 | 0 |
| 6 | 0 | -2.036332E-02 | 1.192201E-03 | 1.332816E-05 | -6.595165E-06 | 0 | 0 |
| 7 | 0 | -2.867198E-02 | 1.661519E-03 | -5.29687E-05 | -7.881696E-06 | 0 | 0 |
| 8 | 0 | -2.551997E-03 | -3.767858E-04 | 7.901097E-06 | -5.689791E-06 | 0 | 0 |
| 9 | 0 | -2.400665E-04 | -1.776187E-05 | 1.579635E-05 | -1.479408E-05 | -3.285398E-07 | 6.354672E-08 |
| 10 | 0 | -3.006845E-02 | 4.70648E-04 | 5.268048E-06 | -1.030203E-05 | 0 | 0 |
| 11 | 0 | -2.597292E-02 | 1.734303E-03 | -1.066114E-04 | -1.158703E-06 | 5.999168E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
