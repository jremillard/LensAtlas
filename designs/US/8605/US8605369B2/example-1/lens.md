# Projection lens, 13 elements, 7.01 mm, f/2.6

- lens: US8605369B2/example-1
- source: US8605369B2
- example: Example 1, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.01
- f_number: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Hong Fu Jin Precision Industry from the patent "Projection lens system with
high resolution and compact size". It has 13 elements with 4 aspheric surfaces. The focal length is
7.01 mm at f/2.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -119.5143 | 5.126748 | 1.525279 / 55.950760 | asphere |
| 2 | 23.87856 | 12.73868 | air | asphere |
| 3 | 50.26009 | 1.864574 | 1.744001 / 44.899072 |  |
| 4 | 19.31296 | 3.596751 | air |  |
| 5 | 16.38402 | 2.306044 | 1.531131 / 55.753858 | asphere |
| 6 | 10.06345 | 6.10837 | air | asphere |
| 7 | -298.061 | 3.792252 | 1.772487 / 49.590644 |  |
| 8 | 25.49962 | 4.537637 | air |  |
| 9 | 44.00633 | 5.525943 | 1.72825 / 28.315013 |  |
| 10 | -54.79348 | 0.8464487 | air |  |
| 11 | -439.6833 | 5.326233 | 1.516798 / 64.198266 |  |
| 12 | -84.18804 | 1.772943 | air |  |
| 13 | -582.5401 | 5.573058 | 1.487489 / 70.441128 |  |
| 14 | -47.16525 | 7.384164 | air |  |
| 15 | 26.76838 | 6.738165 | 1.625886 / 35.713790 |  |
| 16 | -9.901512 | 1.317118 | 1.834 / 37.345047 |  |
| 17 | 19.78821 | 0.4918053 | air |  |
| 18 | 15.61624 | 3.737973 | 1.51742 / 52.150780 | stop |
| 19 | -13.49637 | 0.6368761 | air |  |
| 20 | 28.79612 | 3.746964 | 1.496997 / 81.608364 |  |
| 21 | -9.470331 | 0.8224026 | 1.701542 / 41.148948 |  |
| 22 | 15.24539 | 0.4093521 | air |  |
| 23 | 18.64409 | 3.171194 | 1.487489 / 70.441128 |  |
| 24 | -17.80329 | 21.09532 | air |  |
| 25 | infinity | 1.05 | 1.516798 / 64.198266 | plane plate |
| 26 | infinity | 1.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.1654049E-05 | -1.7123811E-08 | 6.8269893E-12 | -5.6946563E-15 | 1.471007E-17 | -1.5087722E-20 | 5.3163673E-24 |
| 2 | 0 | -2.4879703E-05 | 1.3178559E-07 | -7.1056829E-11 | -8.0353617E-13 | 9.1321857E-16 | 7.7608282E-19 | -1.2353027E-21 |
| 5 | 0 | -1.8895388E-04 | 3.8202434E-07 | -1.782508E-09 | 5.2767848E-12 | 5.6308458E-15 | 1.4484761E-17 | -3.4293024E-19 |
| 6 | 0 | -9.3106332E-05 | -4.5099436E-07 | 4.6854112E-09 | -8.6371934E-13 | 1.8972789E-14 | 5.2651015E-16 | -3.8960328E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.01 | mm | 0.028 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced, the picture is sharp on the axis but spread over about 0.05 mm at 3 mm from the axis, more
  than in example 2. The table may have a misprint. No change of one digit of a radius or space, nor
  of one sign, cures it, so it is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
