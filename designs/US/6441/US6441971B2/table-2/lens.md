# Compact digital camera lens, one glass and two plastic lenses, f = 4.2 mm, f/2.5, front lens of C-ZLAF2

- lens: US6441971B2/table-2
- source: US6441971B2
- example: Table II, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.5
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A very short lens for cameras in telephones. A glass meniscus right behind the stop does most of the
focusing. Two plastic lenses with aspheric faces correct the picture.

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
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -2.73584e-05 | air | stop |
| 2 | 2.058406 | 0.7793137 | 1.80279 / 46.76 (C-ZLAF2) |  |
| 3 | 2.883771 | 0.7532283 | air |  |
| 4 | 3.696814 | 0.6999906 | 1.4917 / 55.31 (acrylic) | asphere |
| 5 | 2.186806 | 0.4870961 | air | asphere |
| 6 | 1.645422 | 1.198582 | 1.4917 / 55.31 (acrylic) | asphere |
| 7 | 3.544696 | 0.3318456 | air | asphere |
| 8 | infinity | 0.55 | 1.5168 / 64.2 (BK7) | cover glass |
| 9 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.5969229E-02 | -1.6164047E-02 | 3.4963476E-02 | -2.1598842E-02 |
| 5 | -22.34914 | 0 | 0 | 0 | 0 |
| 6 | -5.091541 | 0 | 0 | 0 | 0 |
| 7 | 0 | -1.1453885E-02 | -2.3845294E-03 | 3.3512568E-04 | -5.3608643E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies 0.00003 mm behind the front vertex.
- The text gives the aspheric terms for surfaces 66 and 72. Table II shows that surfaces 68 and 74
  are meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
