# Camera lens, 15 elements, 34 mm, f/1.45

- lens: US12674961B2/example-1
- source: US12674961B2
- example: Example 1, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34
- f_number: 1.45
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from a patent on optical systems. It has 15 elements and 3 aspheric surfaces.
The focal length is 34 mm at f/1.45, with a half field of 30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.971 | 1.9 | 1.583 / 59.38 | element 1 |
| 2 | 30.786 | 10.878 | air | asphere |
| 3 | -32.445 | 1.05 | 1.516 / 64.14 | element 2 |
| 4 | 79.633 | 1.294 | air |  |
| 5 | 70.961 | 12.194 | 1.764 / 48.49 | element 3 |
| 6 | -23.782 | 1.4 | 1.855 / 24.8 | element 4 |
| 7 | -59.99 | 0.2 | air |  |
| 8 | 104.12 | 4.816 | 2.001 / 25.46 | element 5 |
| 9 | -104.12 | 4.789 | air |  |
| 10 | 37.327 | 3.399 | 1.595 / 67.74 | element 6 |
| 11 | 64.923 | 1.965 | air |  |
| 12 | 64.445 | 1.3 | 1.77 / 29.74 | element 7 |
| 13 | 37.607 | 4.847 | air |  |
| 14 | infinity | 11.058 | air |  |
| 15 | -26.784 | 4.171 | 1.497 / 81.54 | element 8 |
| 16 | -17.641 | 1.1 | 1.77 / 29.74 | element 9 |
| 17 | -799 | 0.2 | air |  |
| 18 | infinity | 0 | air |  |
| 19 | 65.916 | 8.549 | 1.538 / 74.7 | element 10 |
| 20 | -29.612 | 0.35 | air |  |
| 21 | 108.651 | 7.059 | 1.804 / 46.58 | element 11, asphere |
| 22 | -46.89 | 2.35 | air | asphere |
| 23 | 129.995 | 6.813 | 2.001 / 29.13 | element 12 |
| 24 | -45.734 | 1 | 1.77 / 29.74 | element 13 |
| 25 | 45.734 | 6.33 | air |  |
| 26 | -55.236 | 1.1 | 1.613 / 44.27 | element 14 |
| 27 | 255.135 | 2.229 | 1.923 / 20.88 | element 15 |
| 28 | -255.135 | 15.447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.842516E-06 | -5.037985E-09 | 8.297148E-11 | -4.482158E-13 | 1.281176E-15 | -1.393938E-18 |
| 21 | 0 | -5.695313E-06 | -5.371583E-10 | -4.069557E-13 | -6.560588E-15 | 0 | 0 |
| 22 | 0 | 3.99047E-06 | -9.941354E-10 | 6.139883E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34 | mm | 0.136 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.447 | mm | 0.062 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
