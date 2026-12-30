# Miniature camera lens, 2 elements, 5.18 mm, f/2.11

- lens: US6011660A/table-6
- source: US6011660A
- example: Table 6 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.18
- f_number: 2.11
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 2
elements and 2 aspheric surfaces. The focal length is 5.18 mm at f/2.11, with a half field of 34.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.716 | 4.9 | 1.83962 / 42.7 | element 1 |
| 2 | -6.445 | 0.1 | air |  |
| 3 | 3.98 | 4.2 | 1.49217 / 57.3 | element 2, asphere |
| 4 | 80 | 1 | air | asphere |
| 5 | infinity | 0.8 | 1.51825 / 63.8 |  |
| 6 | infinity | 3.30674 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -6.70638E-04 | -3.62254E-08 | -5.81493E-12 | -8.30664E-15 |
| 4 | 0 | 4.61393E-03 | 5.17765E-07 | 9.64444E-10 | 1.76877E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18 | mm | 0.075 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the table is 1.35 percent longer than printed; the other tables of the patent
  are up to 0.4 percent off too. The radii and thicknesses have few digits.
- The patent prints K = 1 for a sphere. The table below has the usual K = 0.
- The printed image distance 4.81 counts from the last lens with the plate as air of the same
  optical length; the table gives 4.834.
- The table was read by an AI from the text of the patent and traced before it was taken.
