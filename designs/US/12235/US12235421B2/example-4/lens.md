# Wide-angle lens, 11 elements, 33.87 mm, f/1.44

- lens: US12235421B2/example-4
- source: US12235421B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.87
- f_number: 1.44
- half_field_deg: 32.57
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 11 elements and 3 aspheric
surfaces. The focal length is 33.87 mm at f/1.44, with a half field of 32.57 degrees.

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
- Half field: 32.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.679 | 2.26 | 1.69895 / 30.1 | element 1 |
| 2 | 29.765 | 6.74 | air |  |
| 3 | 53.11 | 7.39 | 2.001 / 29.1 | element 2 |
| 4 | -237.078 | 1.84 | 1.51633 / 64.1 | element 3 |
| 5 | 21.849 | 19.33 | air |  |
| 6 | -35.613 | 2 | 1.64769 / 33.8 | element 4 |
| 7 | 33.01 | 12 | 1.7725 / 49.6 | element 5 |
| 8 | -55.208 | 0.4 | air |  |
| 9 | 49.095 | 9.44 | 1.76802 / 49.2 | element 6, asphere |
| 10 | -80.124 | 0.4 | air | asphere |
| 11 | 56.508 | 1.26 | 1.76182 / 26.5 | element 7 |
| 12 | 37.517 | 7.68 | air |  |
| 13 | infinity | 18.47 | air |  |
| 14 | -27.708 | 1.38 | 1.85478 / 24.8 | element 8 |
| 15 | -86.615 | 0.27 | air |  |
| 16 | 87.508 | 6 | 1.7725 / 49.6 | element 9 |
| 17 | -43.137 | 5.04 | air |  |
| 18 | -421.067 | 4 | 1.76802 / 49.2 | element 10, asphere |
| 19 | -60.846 | 7.23 | air |  |
| 20 | -46.936 | 1.64 | 1.51633 / 64.1 | element 11 |
| 21 | -76.686 | 16.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.94572E-06 | -1.87272E-09 | 2.79637E-13 |
| 10 | 0 | 4.97742E-08 | -1.52803E-09 | 2.61249E-12 |
| 18 | 0 | -8.41605E-06 | -3.79274E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.87 | mm | 0.135 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.49 | mm | 0.066 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
