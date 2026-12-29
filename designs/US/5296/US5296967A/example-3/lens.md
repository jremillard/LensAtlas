# Wide angle projection television lens, 107.1 mm F/0.975, example 3

- lens: US5296967A/example-3
- source: US5296967A
- example: Example 3, Tables 3 and 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 107.1
- f_number: 0.975
- half_field_deg: 37.55
- magnification: -0.1043
- wavelength_um: 0.546
- reading: AI

## Description

A very fast and wide lens for a television that throws the picture of a small tube on a large
screen, by U.S. Precision Lens. It has six lenses, only the strongest one of glass. A liquid joins
the last lens to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The terms D to I of the patent are A4 to A14.

## System

- Object at a distance of 1147.656 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.5811 | 11 | 1.49354/57.34 | asphere |
| 2 | 216.141 | 18.62874 | air | asphere |
| 3 | -127.9231 | 11 | 1.49354/57.34 | asphere |
| 4 | -111.5452 | 1.4 | air | asphere |
| 5 | 101.1084 | 38 | 1.51872/64.02 |  |
| 6 | -200.8468 | 1.4 | air |  |
| 7 | 497.9165 | 10 | 1.49354/57.34 | asphere |
| 8 | 348.3251 | 15.91195 | air | asphere |
| 9 | 1705.8051 | 9 | 1.49354/57.34 | asphere |
| 10 | -221.4292 | 34.12141 | air | asphere |
| 11 | -53.6088 | 5.6 | 1.49354/57.34 | asphere |
| 12 | -60.6 | 12 | 1.44000/50.00 | liquid |
| 13 | infinity | 15.8 | 1.55500/50.00 | face plate of the tube |
| 14 | -550 | 0 | air | phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.5682E-07 | -1.4353E-10 | 7.9509E-15 | 3.7989E-19 | -3.3331E-23 | 6.1176E-26 |
| 2 | 0 | 6.5468E-09 | -2.6508E-11 | -2.5955E-14 | 3.3883E-17 | -9.1851E-21 | 7.683E-25 |
| 3 | 0 | 4.8064E-07 | 3.9252E-11 | -1.5559E-14 | 5.9662E-18 | -1.0104E-21 | -2.8993E-25 |
| 4 | 0 | 5.034E-07 | -4.4114E-11 | -1.7961E-16 | -1.5354E-18 | 5.2656E-23 | -1.0394E-25 |
| 7 | 0 | 6.2718E-07 | -3.5534E-13 | -4.8748E-16 | 1.4588E-17 | -2.0099E-21 | 3.2207E-25 |
| 8 | 0 | 2.704E-07 | -7.3215E-12 | -4.173E-15 | 1.0813E-18 | 1.0246E-20 | -3.4198E-24 |
| 9 | 0 | -3.3688E-07 | -8.1073E-10 | 5.6792E-13 | -4.2055E-16 | 1.4221E-19 | -1.4154E-23 |
| 10 | 0 | -1.9123E-07 | 4.5521E-12 | -3.7323E-13 | 2.5629E-16 | -9.3801E-20 | 1.8322E-23 |
| 11 | 0 | -1.2889E-06 | 1.7888E-09 | -1.6741E-12 | 9.0379E-16 | -2.4907E-19 | 2.7852E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 107.1 | mm | 0.428 | printed | Table 4 |
| image | distance from the last surface to the paraxial image | magnification -0.1043 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- The focal lengths of the single lenses in Table 4.

## Notes

- Object distance: calculated from the magnification of Table 4. The paraxial image lies 0.68 from
  the phosphor, the best focus for the full aperture is closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
