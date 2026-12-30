# Catadioptric lens, 11 elements, 12.06 mm, f/1

- lens: US12710628B2/example-2
- source: US12710628B2
- example: Example 2, in text.md
- type: catadioptric lens
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.06
- f_number: 1
- half_field_deg: 50.23
- wavelength_um: 0.5876
- reading: AI

## Description

A catadioptric lens by Canon from a patent on bright imaging lenses with a folded beam. It has 11
elements and 7 aspheric surfaces. The light is folded between a half mirror and a second mirror
face. The focal length is 12.06 mm at f/1, with a half field of 50.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.23 degrees.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 76.753 | 2.5 | 1.48749 / 70.2 | element 1 |
| 2 | sphere | 20.301 | 6.55 | air |  |
| 3 | even asphere | 70.537 | 4.46 | 1.5316 / 55.8 | element 2 |
| 4 | even asphere | 16.63 | 5.19 | air |  |
| 5 | sphere | 30.648 | 8.76 | 1.8081 / 22.8 | element 3 |
| 6 | sphere | 38.051 | 1.78 | air |  |
| 7 | even asphere | 23.414 | 3.26 | 1.5316 / 55.8 | element 4 |
| 8 | even asphere | 27.91 | 2.67 | air |  |
| 9 | sphere | 57.589 | 7 | 1.497 / 81.5 | element 5 |
| 10 | sphere | -76.924 | 2.61 | air |  |
| 11 | sphere | infinity | 2.43 | air |  |
| 12 | sphere | 17.443 | 8.57 | 1.497 / 81.5 | element 6 |
| 13 | sphere | -35.398 | 0.5 | air |  |
| 14 | sphere | -43.619 | 1.5 | 1.85478 / 24.8 | element 7 |
| 15 | sphere | infinity | 1.52 | air |  |
| 16 | even asphere | -103.975 | -1.52 | mirror | element 8 |
| 17 | sphere | infinity | 1.52 | mirror | element 9 |
| 18 | even asphere | -103.975 | 1.83 | 1.5316 / 55.8 | element 10 |
| 19 | even asphere | -33.803 | 0.7 | air |  |
| 20 | sphere | -2391.149 | 3.16 | 1.497 / 81.5 | element 11 |
| 21 | sphere | -37.807 | 11.5 | air | to the image |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.18789E-05 | -2.67733E-07 | 7.79197E-10 | -1.30731E-12 | 1.014E-15 |
| 4 | 0 | 5.88394E-05 | -1.66317E-07 | -1.61763E-09 | 1.04955E-11 | -3.01415E-14 |
| 7 | 0 | -1.1979E-04 | -6.1728E-07 | 4.41932E-09 | -3.35374E-11 | 1.1026E-13 |
| 8 | 0 | -1.24953E-04 | -3.7772E-07 | 3.14488E-09 | -1.52028E-11 | 5.4443E-14 |
| 16 | 0 | 1.94438E-05 | 4.18663E-08 | -1.44043E-09 | 9.06092E-12 | -1.92562E-14 |
| 18 | 0 | 1.94438E-05 | 4.18663E-08 | -1.44043E-09 | 9.06092E-12 | -1.92562E-14 |
| 19 | 0 | 5.98622E-05 | -6.63837E-08 | 5.55235E-09 | -3.2406E-11 | 1.35603E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.06 | mm | 0.0482 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 11.5 | mm | 0.046 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
