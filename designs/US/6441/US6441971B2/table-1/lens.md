# Compact digital camera lens, one glass and two plastic lenses, f = 4.2 mm, f/2.5, front lens of SK16

- lens: US6441971B2/table-1
- source: US6441971B2
- example: Table I, in text.md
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
| 1 | infinity | -3.28937e-05 | air | stop |
| 2 | 1.883689 | 0.8158032 | 1.62041 / 60.32 (SK16) |  |
| 3 | 3.045904 | 0.6753982 | air |  |
| 4 | 3.566412 | 0.6999804 | 1.4917 / 55.31 (acrylic) | asphere |
| 5 | 2.083898 | 0.4980362 | air | asphere |
| 6 | 1.590613 | 1.164754 | 1.4917 / 55.31 (acrylic) | asphere |
| 7 | 3.246891 | 0.3960773 | air | asphere |
| 8 | infinity | 0.55 | 1.523 / 58.6 (B270) | cover glass |
| 9 | infinity | 0.5 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -6.370215E-02 | -1.6150584E-02 | 3.9375843E-02 | -2.6321689E-02 |
| 5 | -19.09159 | 0 | 0 | 0 | 0 |
| 6 | -4.613664 | 0 | 0 | 0 | 0 |
| 7 | 0 | -1.2203864E-02 | -2.6530826E-03 | 3.0428755E-04 | -4.7006906E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.05 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop lies 0.00003 mm behind the front vertex.
- The r⁸ term of surface 4 is printed as -0.039375843 in the text and as +0.039375843 in both claims
  that repeat the table. The plus sign is used: the second lens has nearly the same term with a plus
  sign, and the picture is sharper with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
