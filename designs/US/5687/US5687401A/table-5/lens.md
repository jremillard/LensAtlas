# Zoom lens, 8 elements, 39.137 to 111.532 mm, f/3.7 to 4.8

- lens: US5687401A/table-5
- source: US5687401A
- example: Table 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.137 to 111.532
- f_number: 3.7 to 4.8
- half_field_deg: 28.9 to 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "High variable-power ratio, high aperture ratio,
zoom optical system". It has 8 elements and 4 aspheric surfaces. The focal length is 39.137 to
111.532 mm at f/3.7 to 4.8, with a half field of 28.9 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 39.137 | 3.7 | 28.9 | 1.449 | 7.97 | 20.395 | 7 |
| 2 | 66.07 | 4.2 | 17.8 | 17.305 | 2.643 | 9.867 | 25.1 |
| 3 | 111.532 | 4.8 | 10.9 | 26.762 | 1.373 | 1.679 | 55.398 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.361 | 1.1 | 1.71771 / 27.59 | element 1 |
| 2 | 21.174 | 1.175 | air |  |
| 3 | 21.162 | 3.733 | 1.6685 / 56.65 | element 2 |
| 4 | 56.447 | d4 | air |  |
| 5 | 146.757 | 0.8 | 1.83767 / 32 | element 3 |
| 6 | 11.315 | 3.083 | 1.79941 / 24.91 | element 4 |
| 7 | 65.843 | d7 | air |  |
| 8 | infinity | 3.279 | air | stop |
| 9 | -57.247 | 2.825 | 1.80851 / 24.74 | element 5, asphere |
| 10 | 36.332 | 0.11 | air | asphere |
| 11 | 44.96 | 7.25 | 1.69635 / 55.48 | element 6 |
| 12 | -14.048 | d12 | air | asphere |
| 13 | -41.748 | 3.227 | 1.84666 / 23.78 | element 7 |
| 14 | -25.512 | 1.776 | air | asphere |
| 15 | -18.728 | 1.5 | 1.6968 / 55.46 | element 8 |
| 16 | 115.128 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 48.419 | -2.275E-04 | 1.694E-06 | -3.023E-08 | 1.308E-10 |
| 10 | -46.807 | -4.216E-05 | 1.012E-07 | 1.337E-09 | -5.462E-11 |
| 12 | -0.061 | -2.822E-06 | 2.079E-07 | -5.164E-09 | 5.463E-11 |
| 14 | 1.183 | -2.858E-06 | 2.219E-09 | 1.172E-10 | 2.822E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.137 | mm | 0.157 | printed | Table 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.234822 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 66.07 | mm | 0.264 | printed | Table 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.1 | mm | 0.39642 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 111.532 | mm | 0.446 | printed | Table 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 55.398 | mm | 0.669192 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands directly at the end of the space in front of it, between the second and third
  group. The row S of the patent is surface 8 here, so later surfaces count one more.
- The radius of surface 11 of the patent (12 here) is printed as 14.048. Used here: -14.048, as in
  the other lenses of the patent. Then all focal lengths and back focuses follow to 4 digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
