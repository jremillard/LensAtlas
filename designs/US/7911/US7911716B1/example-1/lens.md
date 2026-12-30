# Projection lens, 5 elements, 15.0831 mm

- lens: US7911716B1/example-1
- source: US7911716B1
- example: first embodiment, tables 1 to 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.0831
- f_number: not given
- half_field_deg: 18.6
- wavelength_um: 0.5876
- reading: AI

## Description

A small projection lens by Young Optics Inc. from the patent "Lens module", for a pocket projector.
It has 5 elements. Light is traced from the screen to the light valve. The focal length is 15.0831
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 280 from surface 1.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.59882 | 1.946158 | 1.631919 / 23.41612 | element 1, asphere |
| 2 | -4.83673 | 0.066615 | air | asphere |
| 3 | 60.59833 | 1.454517 | 1.834 / 37.16049 | element 2 |
| 4 | -13.0373 | 0.050013 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 10.16985 | 1.342347 | 1.772499 / 49.59837 | element 3 |
| 7 | 163.0793 | 0.60942 | air |  |
| 8 | 7.151089 | 0.850136 | 2.019603 / 21.45252 | element 4, asphere |
| 9 | 3.495621 | 11.616 | air | asphere |
| 10 | 10.65 | 3 | 1.620411 / 60.28958 | element 5 |
| 11 | 60 | 1.190511 | air |  |
| 12 | infinity | 0.65 | 1.508469 / 61.1878 | cover glass |
| 13 | infinity | 0.709 | air | to the light valve |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2629 | 0 | 1.2841E-03 | 5.2238E-05 | -4.9978E-06 | 1.1414E-07 | 2.5887E-09 | -1.1938E-10 | 0 |
| 2 | -4.34425 | 0 | -1.0204E-03 | 1.9378E-04 | -1.2096E-05 | 4.9715E-07 | -1.205E-08 | 1.2804E-10 | 0 |
| 8 | 0 | 0 | -1.9043E-03 | 7.5376E-05 | -5.1103E-05 | 1.3235E-05 | -1.5958E-06 | 9.4649E-08 | -2.2435E-09 |
| 9 | 0.070606 | 0 | -7.1111E-03 | 5.0144E-04 | -2.8553E-04 | 7.6527E-05 | -1.1521E-05 | 8.8624E-07 | -2.8534E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.0831 | mm | 0.0603 | printed | lens table of first embodiment, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. 280 mm is calculated from the printed place of the
  light valve.
- The table was read by an AI from the text of the patent and traced before it was taken.
