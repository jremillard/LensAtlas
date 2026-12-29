# Wide angle projection television lens, 74.81 mm F/0.98, example 2

- lens: US5296967A/example-2
- source: US5296967A
- example: Example 2, Tables 2 and 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 74.81
- f_number: 0.98
- half_field_deg: 39.93
- magnification: -0.1073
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

- Object at a distance of 773.2231 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.1238 | 8 | 1.49354/57.34 | asphere |
| 2 | 150.1071 | 11.73334 | air | asphere |
| 3 | -120.5126 | 8 | 1.49354/57.34 | asphere |
| 4 | -117.3231 | 1 | air | asphere |
| 5 | 69 | 27 | 1.59142/61.03 |  |
| 6 | -145.4355 | 1 | air |  |
| 7 | -637.2584 | 4.5 | 1.49354/57.34 | asphere |
| 8 | 512.7397 | 8.21973 | air | asphere |
| 9 | -1560.8311 | 7 | 1.49354/57.34 | asphere |
| 10 | -104.4605 | 25.28039 | air | asphere |
| 11 | -41.8838 | 4 | 1.49354/57.34 | asphere |
| 12 | -42.7 | 9 | 1.44300/50.00 | liquid |
| 13 | infinity | 14.6 | 1.56600/50.00 | face plate of the tube |
| 14 | -350 | 0 | air | phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.1857E-06 | -5.9949E-10 | 7.3505E-14 | 2.8521E-17 | 3.7614E-21 | 2.3315E-24 |
| 2 | 0 | -2.107E-07 | 4.0899E-10 | -6.8147E-13 | 1.093E-15 | -6.9553E-19 | 1.6389E-22 |
| 3 | 0 | 1.5162E-06 | 3.8946E-11 | -2.4176E-13 | -1.7906E-17 | -5.2558E-21 | -3.1562E-25 |
| 4 | 0 | 1.2987E-06 | -5.2083E-10 | 4.817E-14 | -3.6589E-17 | -6.7738E-21 | 8.8584E-24 |
| 7 | 0 | 1.5559E-06 | 3.0835E-10 | -3.9575E-13 | 3.3409E-16 | 1.7969E-19 | -2.0574E-22 |
| 8 | 0 | 1.0035E-06 | 3.6892E-10 | -3.4405E-13 | 8.6351E-17 | 1.9554E-19 | 1.8083E-22 |
| 9 | 0 | -7.2694E-07 | -4.3263E-09 | 1.0695E-11 | -1.5654E-14 | 1.1131E-17 | -2.5901E-21 |
| 10 | 0 | -5.2954E-07 | 1.3193E-09 | -4.7572E-12 | 8.8568E-15 | -7.8968E-18 | 3.2523E-21 |
| 11 | 0 | -6.361E-06 | 1.5988E-08 | -3.1292E-11 | 3.26E-14 | -1.7221E-17 | 3.3709E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 74.81 | mm | 0.299 | printed | Table 4 |
| image | distance from the last surface to the paraxial image | magnification -0.1073 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- The focal lengths of the single lenses in Table 4.

## Notes

- Object distance: calculated from the magnification of Table 4. The paraxial image lies 0.82 from
  the phosphor, the best focus for the full aperture is closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
