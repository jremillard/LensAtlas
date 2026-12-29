# Wide angle projection television lens, 77.96 mm F/0.947, example 1

- lens: US5296967A/example-1
- source: US5296967A
- example: Example 1, Tables 1 and 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 77.96
- f_number: 0.947
- half_field_deg: 38.1
- magnification: -0.0826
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

- Object at a distance of 1013.786 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.7951 | 8 | 1.49354/57.34 | asphere |
| 2 | 168.2725 | 15.09215 | air | asphere |
| 3 | -157.3325 | 9 | 1.49354/57.34 | asphere |
| 4 | -117.4165 | 1 | air | asphere |
| 5 | 80.2943 | 28 | 1.64128/55.20 |  |
| 6 | -158.5687 | 1 | air |  |
| 7 | 472.2124 | 5 | 1.49354/57.34 | asphere |
| 8 | 124.9835 | 7.93515 | air | asphere |
| 9 | 12630.6299 | 8 | 1.49354/57.34 | asphere |
| 10 | -115.8354 | 25.07228 | air | asphere |
| 11 | -46.2755 | 4 | 1.49354/57.34 | asphere |
| 12 | -45 | 10 | 1.43300/50.00 | liquid |
| 13 | infinity | 13 | 1.56000/50.00 | face plate of the tube |
| 14 | -350 | 0 | air | phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.0773E-06 | -4.8121E-10 | 5.9208E-14 | 2.1144E-17 | 1.4723E-21 | -4.3679E-25 |
| 2 | 0 | -1.0861E-07 | 3.735E-10 | -6.2577E-13 | 8.0409E-16 | -4.1164E-19 | 7.6817E-23 |
| 3 | 0 | 1.3182E-06 | 6.1627E-11 | -1.0535E-13 | -4.3847E-17 | -1.3007E-20 | -3.4893E-24 |
| 4 | 0 | 1.1142E-06 | -4.4386E-10 | 6.7432E-14 | -3.2528E-17 | -2.0555E-20 | 2.5439E-24 |
| 7 | 0 | 1.0338E-06 | -2.0472E-10 | 4.4943E-14 | 1.5481E-16 | 7.4959E-20 | -5.232E-23 |
| 8 | 0 | 4.8285E-07 | 7.7793E-12 | -8.2828E-13 | 5.091E-16 | 2.1783E-19 | -2.9646E-22 |
| 9 | 0 | -1.8051E-07 | -4.0326E-09 | 7.9917E-12 | -1.079E-14 | 7.0376E-18 | -1.6617E-21 |
| 10 | 0 | -9.8972E-08 | 1.1325E-09 | -4.1976E-12 | 6.467E-15 | -4.7219E-18 | 1.5976E-21 |
| 11 | 0 | -5.6916E-06 | 1.2933E-08 | -2.4494E-11 | 2.52E-14 | -1.3291E-17 | 2.6766E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77.96 | mm | 0.312 | printed | Table 4 |
| image | distance from the last surface to the paraxial image | magnification -0.0826 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- The focal lengths of the single lenses in Table 4.

## Notes

- Object distance: calculated from the magnification of Table 4. The paraxial image lies -0.35 from
  the phosphor, the best focus for the full aperture is closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
