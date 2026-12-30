# Folded telephoto lens for a phone, 3 elements, 10 mm, f/2.1

- lens: US10437023B2/table-6
- source: US10437023B2
- example: Table 6, in text.md
- type: phone camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.1
- half_field_deg: 12.55
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with three
refractive lenses". It has 3 elements with 5 aspheric surfaces. The focal length is 10 mm at f/2.1,
with a half field of 12.55 degrees. A prism bends the light by 90 degrees between the first lens and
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
- Half field: 12.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7049 | air | stop |
| 2 | 4.1908 | 0.9349 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.5361 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.5361 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.2401 | air |  |
| 6 | 23.2221 | 1.1 | 1.651 / 21.5 | asphere |
| 7 | 3.91 | 1.6457 | air | asphere |
| 8 | 2.5271 | 1.31 | 1.545 / 55.9 | asphere |
| 9 | 3.3298 | 2.0649 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 11 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.2763E-04 | -2.38687E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.66965E-02 | 8.53386E-03 | -6.32611E-03 | 3.37289E-03 | -1.10753E-03 | 2.07907E-04 | -1.95047E-05 | 6.02309E-07 |
| 7 | 0 | -2.17812E-02 | 6.71712E-03 | -1.95176E-03 | 4.87582E-04 | -6.2335E-05 | 1.42163E-06 | 0 | 0 |
| 8 | 0 | -9.21295E-03 | -5.98333E-03 | 6.02221E-03 | -3.45128E-03 | 1.16209E-03 | -2.30826E-04 | 2.50104E-05 | 0 |
| 9 | 0 | 4.36565E-04 | -4.11661E-03 | 2.4727E-03 | -5.98747E-04 | -5.97803E-05 | 6.67851E-05 | -1.26669E-05 | 7.50902E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Up to about 8 degrees the image is sharp. Beyond that the calculated blur grows, to 0.5 mm at the
  edge of the field. One of the aspheric terms of surface 8 or 9 is probably misprinted; which one
  could not be proven.
- The table was read by an AI from the text of the patent and traced before it was taken.
