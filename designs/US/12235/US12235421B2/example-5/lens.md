# Wide-angle lens, 11 elements, 26.7 mm, f/1.44

- lens: US12235421B2/example-5
- source: US12235421B2
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.7
- f_number: 1.44
- half_field_deg: 39.02
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 11 elements and 3 aspheric
surfaces. The focal length is 26.7 mm at f/1.44, with a half field of 39.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.771 | 2.26 | 1.70154 / 41.2 | element 1 |
| 2 | 28.953 | 11.38 | air |  |
| 3 | 70.479 | 9.79 | 2.001 / 29.1 | element 2 |
| 4 | -77.769 | 1.84 | 1.54072 / 47.2 | element 3 |
| 5 | 28.154 | 17.02 | air |  |
| 6 | -34.552 | 2 | 1.60342 / 38 | element 4 |
| 7 | 46.372 | 14.34 | 1.7725 / 49.6 | element 5 |
| 8 | -38.79 | 0.4 | air |  |
| 9 | 31.27 | 7.77 | 1.76802 / 49.2 | element 6, asphere |
| 10 | -306.54 | 0.4 | air | asphere |
| 11 | 205.045 | 2 | 1.85478 / 24.8 | element 7 |
| 12 | 37.51 | 12.74 | air |  |
| 13 | infinity | 10.03 | air |  |
| 14 | -26.478 | 2 | 1.69895 / 30.1 | element 8 |
| 15 | -45.919 | 0.27 | air |  |
| 16 | 112.739 | 6 | 1.497 / 81.5 | element 9 |
| 17 | -37.281 | 5.54 | air |  |
| 18 | -155.139 | 3 | 1.5311 / 55.9 | element 10, asphere |
| 19 | -44.298 | 0.5 | air |  |
| 20 | 48.577 | 3.96 | 1.497 / 81.5 | element 11 |
| 21 | 67.258 | 20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -4.79445E-07 | -2.54333E-10 | 3.69344E-13 |
| 10 | 0 | 3.41648E-06 | -2.47237E-09 | 2.27433E-12 |
| 18 | 0 | -1.18783E-05 | -3.76022E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.7 | mm | 0.107 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20 | mm | 0.08 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Lost sign and point:** A4 of surface 9 is printed as "479445e-007". It is read as -4.79445e-007:
  only then the light meets (blur on the axis 0.01 mm; 0.59 mm with a plus sign).
- The table was read by an AI from the text of the patent and traced before it was taken.
