# Projection lens, 6 elements, 14.051 mm

- lens: US7911716B1/example-2
- source: US7911716B1
- example: second embodiment, tables 4 to 6, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 14.051
- f_number: not given
- half_field_deg: 20.165
- wavelength_um: 0.5876
- reading: AI

## Description

A small projection lens by Young Optics Inc. from the patent "Lens module", for a pocket projector.
It has 6 elements. Light is traced from the screen to the light valve. The focal length is 14.051
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.165 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.56726 | 0.774597 | 1.69592 / 32.73821 | element 1 |
| 2 | -49.3447 | 1.068661 | air |  |
| 3 | -8.85348 | 1.277076 | 1.804581 / 45.99062 | element 2 |
| 4 | -6.7022 | 0.05 | air |  |
| 5 | 10.89912 | 1.5055 | 1.806073 / 40.70956 | element 3, asphere |
| 6 | -25.2964 | 0 | air | asphere |
| 7 | infinity | 0.01962 | air | stop |
| 8 | 7.321552 | 1.415775 | 1.7746 / 44.57834 | element 4, asphere |
| 9 | 12.7861 | 0.739861 | air | asphere |
| 10 | 76.02054 | 0.782778 | 1.84241 / 22.95441 | element 5 |
| 11 | 5.662418 | 9.795562 | air |  |
| 12 | 10.6557 | 2.982835 | 1.67511 / 60.28958 | element 6 |
| 13 | 60.51079 | 1.325 | air |  |
| 14 | infinity | 0.65 | 1.508469 / 61.1878 | cover glass |
| 15 | infinity | 0.709 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | -19.3573 | 0 | 1.5405E-03 | -1.31E-05 | 4.6944E-06 | -4.3711E-07 | -3.5285E-09 | 2.5518E-09 | -1.0934E-10 |
| 6 | -69.443 | 0 | 2.2331E-03 | -1.1417E-04 | -8.3352E-08 | 7.0387E-07 | -4.9956E-08 | 9.862E-10 | -1.5635E-11 |
| 8 | -4.77467 | 0 | 3.6161E-03 | -5.764E-06 | -2.8501E-05 | 4.6477E-06 | -3.3397E-07 | 1.5224E-08 | -4.8052E-10 |
| 9 | -96.2801 | 0 | 3.7748E-03 | -6.0345E-04 | 1.3846E-04 | -2.2658E-05 | 2.5427E-06 | -1.5636E-07 | 3.6694E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.051 | mm | 0.0562 | printed | lens table of second embodiment, tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. 500 mm is calculated from the printed place of the
  light valve.
- The table was read by an AI from the text of the patent and traced before it was taken.
