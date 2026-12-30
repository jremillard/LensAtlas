# Camera lens, 2 elements, 1 mm, f/2.8

- lens: US6577456B2/embodiment-3
- source: US6577456B2
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 33.55
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens". It has 2 elements
and 3 aspheric surfaces. The focal length is 1 mm at f/2.8, with a half field of 33.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3869 | 1.50848 / 56.4 | element 1 |
| 2 | -3.3522 | 0.0553 | air | asphere |
| 3 | 2.5028 | 0.6633 | 1.497 / 81.6 | element 2, asphere |
| 4 | -0.6387 | 0.8371345 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.3976 | 1.3491E+00 | 6.3655E-02 | 6.8385E-04 | 3.2039E-07 |
| 3 | 23.663 | 1.4853E+00 | -3.3679E+00 | -1.2562E-02 | 1.6076E-02 |
| 4 | -1.013155 | 4.6925E-01 | -8.1002E-02 | -1.3563E-01 | -1.0502E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A4 of surface 4 is printed as 4.6925 and taken as 0.46925 (the power of ten is
  lost). As printed the rays do not meet; with 0.46925 the axis and the field up to 30 degrees are
  sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
