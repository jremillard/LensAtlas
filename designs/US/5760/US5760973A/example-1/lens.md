# Camera lens, 7 elements, 28.1 mm, f/2.86

- lens: US5760973A/example-1
- source: US5760973A
- example: Example 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.1
- f_number: 2.86
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Compact wide-angle lens system". It has 7
elements and 2 aspheric surfaces. The focal length is 28.1 mm at f/2.86, with a half field of 37.2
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
| 1 | 28.1 | 2.86 | 37.2 | 17.21803 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.427 | 1 | 1.64769 / 33.8 | element 1, asphere |
| 2 | 48.935 | 0.08 | air |  |
| 3 | 12.031 | 3.43 | 1.757 / 47.7 | element 2 |
| 4 | -14.84 | 0.9 | 1.68893 / 31.2 | element 3 |
| 5 | -36.502 | 0.8 | air |  |
| 6 | infinity | 2.41 | air | stop |
| 7 | -10.144 | 0.8 | 1.48749 / 70.4 | element 4 |
| 8 | 34.733 | 4.37 | 1.835 / 43 | element 5 |
| 9 | -8.514 | 0.8 | 1.74077 / 27.8 | element 6 |
| 10 | -19.156 | 2.45 | air |  |
| 11 | -9.27 | 1.2 | 1.60342 / 38 | element 7, asphere |
| 12 | -16.394 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.0665 | -2.72E-05 | -1.415E-06 | 4.466E-08 | -6.139E-10 |
| 11 | 0.5327 | -8.3178E-05 | 2.884E-06 | -1.0011E-07 | 1.0731E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.1 | mm | 0.112 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0058 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
