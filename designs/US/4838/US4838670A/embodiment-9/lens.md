# Projection television lens, 5 lenses, F/1.04, f = 104.79 mm

- lens: US4838670A/embodiment-9
- source: US4838670A
- example: embodiment 9, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 104.79
- f_number: 1.04
- half_field_deg: 28.57
- magnification: -0.134228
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

- Object at a distance of 947.94 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.014 | 19.75 | 1.49305 / 55 | asphere |
| 2 | 362.247 | 22.95 | air | asphere |
| 3 | -5000 | 3.5 | 1.59061 / 31 | asphere |
| 4 | 142.304 | 10 | air | asphere |
| 5 | 93.69 | 30 | 1.59162 / 61 |  |
| 6 | -116 | 7.1 | air |  |
| 7 | 1380 | 6.25 | 1.49305 / 55 | asphere |
| 8 | 1030 | 42.75 | air | asphere |
| 9 | -56 | 5.5 | 1.62444 / 36.3 |  |
| 10 | infinity | 15.99 | 1.41 | cooling liquid |
| 11 | infinity | 7 | 1.5423 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1595 | -1.0005E-07 | -2.3483E-11 | 4.9764E-15 | -2.5401E-18 |
| 2 | 42.887 | 2.1347E-07 | -2.4012E-11 | 6.8561E-15 | -1.856E-18 |
| 3 | 100 | -2.9903E-07 | -1.2852E-10 | -3.5338E-14 | 1.3955E-17 |
| 4 | -4.4996 | 6.9215E-08 | -1.0226E-10 | -7.3473E-14 | 2.5093E-17 |
| 7 | 0.7944 | -4.1548E-07 | -9.0286E-10 | 8.8047E-14 | -1.283E-17 |
| 8 | 2.2086 | 1.2287E-07 | -1.0055E-09 | 2.3193E-13 | -3.9247E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 104.79 | mm | 0.419 | printed | embodiment 9 in text.md |
| magnification | magnification |  | -0.134228 |  | 0.000537 | printed | embodiment 9 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.83 | printed | embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table begins with a flat color filter, 2 mm thick. It stands before the first surface and does
  not change the picture. It is left out.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The paraxial image lies 0.64 mm behind the phosphor.
- The table was read by an AI from the text of the patent and traced before it was taken.
