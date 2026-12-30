# Wide-angle lens, 18 elements, 20.6 mm, f/1.46

- lens: US12674961B2/example-4
- source: US12674961B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 1.46
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 18 elements and 3 aspheric
surfaces. The focal length is 20.6 mm at f/1.46, with a half field of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.345 | 2.3 | 1.583 / 59.38 | element 1 |
| 2 | 20.063 | 6.914 | air | asphere |
| 3 | 55.132 | 1 | 1.497 / 81.54 | element 2 |
| 4 | 21.889 | 12.115 | air |  |
| 5 | -28.009 | 1.2 | 1.497 / 81.54 | element 3 |
| 6 | 186.975 | 0.2 | air |  |
| 7 | 55.468 | 9.453 | 1.804 / 46.53 | element 4 |
| 8 | -24.295 | 1.05 | 1.847 / 23.78 | element 5 |
| 9 | -70.642 | 0.2 | air |  |
| 10 | 202.287 | 2.403 | 2.001 / 29.13 | element 6 |
| 11 | -125.144 | 7.089 | air |  |
| 12 | 58.52 | 1.839 | 1.595 / 67.74 | element 7 |
| 13 | 124.475 | 2.716 | air |  |
| 14 | infinity | 1.782 | air |  |
| 15 | 395.702 | 3.263 | 1.954 / 32.32 | element 8 |
| 16 | -52.934 | 1 | 1.604 / 20.81 | element 9 |
| 17 | -34.417 | 0.996 | 1.613 / 44.27 | element 10 |
| 18 | 153.099 | 8.337 | air |  |
| 19 | -27.375 | 3.962 | 1.439 / 94.66 | element 11 |
| 20 | -16.142 | 0.9 | 1.77 / 29.74 | element 12 |
| 21 | -74.284 | 0.15 | air |  |
| 22 | 43.364 | 6.929 | 1.497 / 81.54 | element 13 |
| 23 | -30.417 | 0.15 | air |  |
| 24 | 233.926 | 4.767 | 1.804 / 46.58 | element 14, asphere |
| 25 | -39.719 | 1.999 | air | asphere |
| 26 | 153.817 | 4.496 | 1.804 / 46.53 | element 15 |
| 27 | -43.791 | 1 | 1.77 / 29.74 | element 16 |
| 28 | 32.158 | 6.596 | air |  |
| 29 | 603.874 | 1 | 1.613 / 44.27 | element 17 |
| 30 | 34.319 | 5.869 | 1.954 / 32.32 | element 18 |
| 31 | 5224.302 | 15.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.464849E-06 | -7.189256E-09 | -9.776918E-12 | 2.265032E-14 | -1.680768E-16 |
| 24 | 0 | -1.454983E-05 | -3.772205E-09 | 1.829933E-11 | 1.771958E-13 | 0 |
| 25 | 0 | 3.345623E-06 | -1.979595E-09 | 1.910633E-11 | 2.159794E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.6 | mm | 0.0824 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 15.526 | mm | 0.062 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
