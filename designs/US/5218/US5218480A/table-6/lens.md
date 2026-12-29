# Wide-angle projection lens with a long back distance, 40.5 mm, F/2.87

- lens: US5218480A/table-6
- source: US5218480A
- example: Table 6, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 40.5
- f_number: 2.87
- half_field_deg: 42.0
- magnification: -0.04673
- wavelength_um: 0.54607
- reading: AI

## Description

A wide-angle projection lens by U.S. Precision Lens, from the patent "Retrofocus wide angle lens".
It throws the pictures of liquid crystal panels on a large screen. The long distance to the panels
leaves room for the mirrors that join the three colors. The first group spreads the light, the
second one collects it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 809.2232 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.2828 | 7 | 1.49354 / 57.34 | asphere |
| 2 | 42.2151 | 30.883 | air |  |
| 3 | 111.8497 | 6 | 1.49354 / 57.34 |  |
| 4 | 46.1144 | 27.3549 | air | asphere |
| 5 | 245.3543 | 10 | 1.49354 / 57.34 | asphere |
| 6 | -148.5418 | 16 | air |  |
| 7 | -336.6699 | 2.5 | 1.81080 / 40.40 |  |
| 8 | 18.6212 | 15 | 1.81264 / 25.27 |  |
| 9 | 62.8765 | 1 | air |  |
| 10 | 70.113 | 14 | 1.57829 / 41.25 |  |
| 11 | -23.7888 | 2 | 1.81080 / 40.40 |  |
| 12 | -206.8242 | 23.1 | air |  |
| 13 | infinity | -4.3878 | air | stop |
| 14 | 490.3304 | 15 | 1.51872 / 64.02 |  |
| 15 | -39.3481 | 3.5 | 1.81264 / 25.27 |  |
| 16 | -1039.843 | 4.2183 | air |  |
| 17 | -118 | 7 | 1.49354 / 57.34 |  |
| 18 | -63.3925 | 0.2 | air | asphere |
| 19 | -1029.789 | 18.9556 | 1.51872 / 64.02 |  |
| 20 | -57.1428 | 0 | air |  |
| 21 | -177.7165 | 18.147 | 1.51872 / 64.02 |  |
| 22 | -61.2271 | 170 | air |  |
| 23 | infinity | 3.5 | 1.51872 / 64.02 |  |
| 24 | infinity | -0.0229 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.8755E-07 | 1.8026E-12 | -1.3107E-13 | 8.1066E-17 | -1.9327E-20 | 1.8622E-24 |
| 4 | 0 | 1.9799E-07 | -5.4141E-10 | 2.5665E-13 | 1.765E-16 | 1.0338E-19 | -3.0784E-22 |
| 5 | 0 | 1.2025E-06 | 7.1844E-10 | 5.1745E-13 | 3.9564E-16 | 2.1664E-19 | -3.0784E-22 |
| 18 | 0 | 1.6304E-06 | 4.2299E-10 | 6.0173E-13 | -2.6955E-16 | -1.3124E-19 | 8.254E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.5 | mm | 0.081 | printed | Table 9 |
| magnification | magnification |  | -0.04673 |  | 0.000187 | printed | Table 9 |
| bf | paraxial image from the last surface of the table |  | -0.0229 | mm | 0.17 | printed | last distance of Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 10 prints its distance from the last surface of the first group, 23.1 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
