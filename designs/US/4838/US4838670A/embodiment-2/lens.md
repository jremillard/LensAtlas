# Projection television lens, 5 lenses, F/1, f = 90 mm

- lens: US4838670A/embodiment-2
- source: US4838670A
- example: embodiment 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.0
- f_number: 1.0
- half_field_deg: 30.8
- magnification: -0.125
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

- Object at a distance of 850.96 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.837 | 12 | 1.49425 / 55 | asphere |
| 2 | 300.007 | 2.38 | air | asphere |
| 3 | 141.212 | 3.5 | 1.5713 / 33.7 | asphere |
| 4 | 91.737 | 20.33 | air |  |
| 5 | 104.557 | 30 | 1.59162 / 61 |  |
| 6 | -121.857 | 1 | air |  |
| 7 | -3570.313 | 11.78 | 1.49425 / 55 |  |
| 8 | -214.323 | 46.87 | air | asphere |
| 9 | -40.404 | 3.5 | 1.49425 / 55 | asphere |
| 10 | infinity | 13 | 1.4119 | cooling liquid |
| 11 | infinity | 11.5 | 1.5423 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.98141E-07 | -3.68145E-10 | -5.18148E-14 | 0 |
| 2 | 0 | 5.88184E-08 | -5.73204E-11 | -1.31709E-13 | 0 |
| 3 | 0 | 3.49194E-07 | 2.45223E-10 | -1.44608E-13 | 0 |
| 8 | 0 | 1.0399E-07 | -1.49714E-10 | 3.79502E-14 | 0 |
| 9 | -2.92582 | -6.49927E-06 | 2.15944E-09 | -9.65528E-13 | 1.58834E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | embodiment 2 in text.md |
| magnification | magnification |  | -0.125 |  | 0.0005 | printed | embodiment 2 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
