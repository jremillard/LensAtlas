# Small camera lens, 4 elements, 4.9 mm, f/3

- lens: US7009784B2/embodiment-2
- source: US7009784B2
- example: Numerical data 2
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9
- f_number: 3.0
- half_field_deg: 31.0
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens of four elements for digital cameras and mobile phones. The stop lies between the first
and the second one. By Olympus, from the patent "Imaging optical system and electronic apparatus
using the same".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -300 | 0.58 | 1.5256 / 56.4 | asphere |
| 2 | -4.47 | 0.05 | air | asphere |
| 3 | infinity | 0.18 | air | stop |
| 4 | 3.09 | 0.73 | 1.5256 / 56.4 | asphere |
| 5 | 39.05 | 0.79 | air | asphere |
| 6 | -0.71 | 0.5 | 1.5839 / 30.2 | asphere |
| 7 | -1.34 | 0.07 | air | asphere |
| 8 | 2.58 | 2 | 1.5256 / 56.4 | asphere |
| 9 | 172.93 | 2.13 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.00078982 | -6.4843E-02 | -6.6742E-03 | 0 |
| 2 | 2.33 | -6.1688E-02 | 5.7802E-03 | 0 |
| 4 | 7.8059 | -4.7936E-02 | 7.9572E-03 | 0 |
| 5 | 0 | -7.8795E-04 | -1.8639E-02 | -7.5368E-03 |
| 6 | -0.92508 | 2.3395E-01 | -6.4281E-02 | 4.906E-04 |
| 7 | -1.0226 | 8.2018E-02 | 1.6439E-02 | -7.2317E-04 |
| 8 | -12.345 | 6.7656E-04 | -3.67E-05 | 0 |
| 9 | -0 | 1.4777E-03 | -8.6051E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9 | mm | 0.0196 | printed | text before numerical data 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height is printed too: 3 mm.
- **Misprint corrected:** A4 of surface 2 is printed as -6.1688 x 10^-3 here and as -6.1688 x 10^-2
  in the first embodiment. The two powers of ten are changed over: that makes the
  first embodiment sharp to about 0.01 mm, and this one much better than as printed.
- **Doubtful values:** the lens is still not sharp: the rays spread over 0.06 mm on the axis and 1 mm
  at the edge of the field, at the full aperture. Two causes are possible. Surface 2 has the same
  digits as in the first embodiment, so its values may belong to that lens. And A4 of surface 4 is
  negative here and positive in the other three; with +4.7936 x 10^-2 and K = -7.8059 the spread is
  0.03 to 0.07 mm. Neither is proven, so both surfaces are kept.
- The table prints "x 11^-3" for A4 of surface 9. Read as 10^-3.
- The focal length calculated from the table is 4.927, 0.6 % above the printed 4.90. The radii have
  only two or three digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
