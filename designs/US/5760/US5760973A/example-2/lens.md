# Camera lens, 7 elements, 28.8 mm, f/2.89

- lens: US5760973A/example-2
- source: US5760973A
- example: Example 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.8
- f_number: 2.89
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Compact wide-angle lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 28.8 mm at f/2.89, with a half field of 36.5
degrees. The table gives 1 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 |
|---|---|---|---|---|
| 1 | 28.8 | 2.89 | 36.5 | 19.56999 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.372 | 0.9 | 1.68682 / 30.1 | element 1, asphere |
| 2 | 36.978 | 0.1 | air |  |
| 3 | 12.359 | 3.39 | 1.82907 / 37.7 | element 2 |
| 4 | -12.344 | 0.8 | 1.75273 / 26.79 | element 3 |
| 5 | -44.069 | 0.8 | air |  |
| 6 | infinity | 2.15 | air | stop |
| 7 | -11.067 | 0.8 | 1.54331 / 47.8 | element 4 |
| 8 | 30.398 | 4.28 | 1.834 / 37.3 | element 5 |
| 9 | -7.748 | 0.8 | 1.74512 / 27.1 | element 6 |
| 10 | -19.873 | 1.89 | air |  |
| 11 | -9.934 | 1 | 1.62765 / 34.7 | element 7, asphere |
| 12 | -16.185 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.6157 | -1.981E-05 | -1.4141E-06 | 4.4671E-08 | -6.2712E-10 |
| 11 | 0.8971 | -5.8969E-05 | 3.4204E-06 | -1.2977E-07 | 1.8051E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: radius 12 is printed as -12.185 and taken as -16.185. Then the focal length is
  28.798 (printed 28.8) instead of 23.05, and the ratio of the powers of the first and fourth parts
  is 1.96, as printed.
- K of surface 1 is printed as "0.61.57" and read as 0.6157.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0054 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
