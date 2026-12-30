# Projection lens, 15 elements, 5.87 mm

- lens: US7466501B1/table-1
- source: US7466501B1
- example: first embodiment, tables 1 and 2, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with a very large field of view by Young Optics Inc. from the patent "Fixed-focus
lens", for the back of rear projection television sets. It has 15 elements. Light is traced from the
screen to the light valve. The focal length is 5.87 mm (calculated).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 57.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.5707 | 5 | 1.49 / 57.4 | element 1, asphere |
| 2 | 31.3658 | 7.3413 | air | asphere |
| 3 | 57.2195 | 5 | 1.49 / 57.4 | element 2, asphere |
| 4 | 67.5813 | 14.3955 | air | asphere |
| 5 | -124.716 | 3 | 1.83 / 37.2 | element 3 |
| 6 | 28.9753 | 14.7792 | air |  |
| 7 | -31.786 | 3.9095 | 1.7 / 55.5 | element 4 |
| 8 | -42.8078 | 0.2 | air |  |
| 9 | 433.1714 | 7.2839 | 1.73 / 28.5 | element 5 |
| 10 | -66.5743 | 79.52 | air |  |
| 11 | 34.2322 | 3.4728 | 1.85 / 23.8 | element 6 |
| 12 | 142.8329 | 13.0682 | air |  |
| 13 | infinity | 1.2775 | air | stop |
| 14 | -322.9126 | 3.0042 | 1.57 / 56.4 | element 7 |
| 15 | -79.0336 | 0.2 | air |  |
| 16 | 74.522 | 1.2 | 1.8 / 46.6 | element 8 |
| 17 | 14.227207 | 9.2353 | 1.52 / 64.2 | element 9 |
| 18 | -14.227206 | 2 | 1.81 / 25.4 | element 10 |
| 19 | 129.280835 | 0.2 | air |  |
| 20 | 26.103933 | 11.2968 | 1.5 / 81.6 | element 11 |
| 21 | -14.820449 | 2 | 1.83 / 42.7 | element 12 |
| 22 | -21.036314 | 0.2 | air |  |
| 23 | -71.765942 | 2 | 1.83 / 42.7 | element 13 |
| 24 | 20.861134 | 9.609 | 1.5 / 81.6 | element 14 |
| 25 | -63.689487 | 0.6836 | air |  |
| 26 | 47.619432 | 7.1325 | 1.81 / 25.4 | element 15 |
| 27 | -67.432502 | 26.2908 | air |  |
| 28 | infinity | 1.05 | 1.51 / 63.1 | cover glass |
| 29 | infinity | 1.1 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -13.8381 | 6.39762E-06 | -2.75128E-09 | 7.78082E-13 | -4.06746E-17 | -4.11126E-20 | 9.20639E-24 |
| 2 | -0.73295 | -2.76306E-05 | 5.22676E-08 | -4.86789E-11 | 1.9575E-14 | -1.71759E-18 | -5.1999E-22 |
| 3 | 0.1983 | -1.33525E-05 | 1.63135E-08 | -9.34728E-12 | 1.85417E-15 | 2.43491E-19 | 0 |
| 4 | 0.959951 | 2.79391E-05 | -3.22396E-08 | -5.58667E-12 | 6.78597E-14 | -2.82576E-17 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.1 | mm | 0.4 | printed | lens table of first embodiment, tables 1 and 2 in text.md; the wide tolerance is for the rounded indices |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass of surface 5 is printed as 1.59 / 61.3. With it the focal length is 7.3 mm, the light is
  not sharp anywhere near the light valve, and the condition 13 < d/f < 14 of the patent is not met.
  With 1.83 / 37.2, the glass of the same lens in the second embodiment, the image lies 1.09 mm
  behind the cover glass (printed 1.1 mm), the light is sharp over the whole field and d/f is 13.6.
  That glass is used here.
- The indices are printed with two decimals only. They are kept, so the focal length 5.77 mm and the
  focus are off by a little. With the usual indices of these glasses (1.51680 for 1.52 / 64.2,
  1.84666 for 1.85 / 23.8 and so on) the focal length is 5.869 mm and the light is sharp 1.09 mm
  behind the cover glass, where the patent has 1.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
