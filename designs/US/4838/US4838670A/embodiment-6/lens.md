# Projection television lens, 5 lenses, F/1.04, f = 86.3 mm

- lens: US4838670A/embodiment-6
- source: US4838670A
- example: embodiment 6, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.3
- f_number: 1.04
- half_field_deg: 34.6
- magnification: -0.12987
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projection television, by Konica. It throws the picture of a small, very bright picture
tube onto a large screen; a set has three of them, for red, green and blue. Glass lenses carry most
of the power, and plastic lenses with aspheric surfaces correct the picture. A liquid between the
last lens and the tube cools the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (546.1 nm for the glass lens group in the middle, 543 nm for the others); the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 816.95 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.359 | 15.32 | 1.49407 / 55 | asphere |
| 2 | -562.04 | 13.85 | air | asphere |
| 3 | -358.084 | 3.47 | 1.57096 / 33.7 | asphere |
| 4 | 300 | 14.84 | air |  |
| 5 | 161.947 | 20.34 | 1.59143 / 61 |  |
| 6 | -110.907 | 6.51 | air |  |
| 7 | 408.278 | 7 | 1.49407 / 55 |  |
| 8 | -748.692 | 42.36 | air | asphere |
| 9 | -30.86 | 3.47 | 1.49407 / 55 | asphere |
| 10 | -47.511 | 6.02 | 1.4455 / 64.4 | cooling liquid |
| 11 | infinity | 10.3 | 1.54212 / 59.5 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.122296 | -4.37242E-07 | -1.46646E-10 | -9.68293E-14 | 0 |
| 2 | -0.0662788 | -1.67184E-07 | -1.72941E-10 | 3.63915E-14 | 0 |
| 3 | 0.00490355 | -4.66618E-07 | 1.04631E-10 | 6.16645E-14 | 0 |
| 8 | -0.0185485 | -2.06671E-08 | 2.7247E-11 | -2.93326E-14 | 0 |
| 9 | -3.23647 | -8.34782E-06 | 4.71201E-09 | -1.90141E-12 | 2.49407E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.3 | mm | 0.345 | printed | embodiment 6 in text.md |
| magnification | magnification |  | -0.12987 |  | 0.000519 | printed | embodiment 6 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.39 | printed | embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.3 mm in front of the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
