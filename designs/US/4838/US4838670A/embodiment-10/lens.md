# Projection television lens, 5 lenses, F/1.04, f = 95.15 mm

- lens: US4838670A/embodiment-10
- source: US4838670A
- example: embodiment 10, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 95.15
- f_number: 1.04
- half_field_deg: 32.73
- magnification: -0.11764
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

- Object at a distance of 970.49 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.65 | 21 | 1.49305 / 55 | asphere |
| 2 | 453.663 | 19 | air | asphere |
| 3 | -442.551 | 4 | 1.59061 / 31 | asphere |
| 4 | 182.031 | 9 | air | asphere |
| 5 | 119.64 | 27 | 1.59162 / 61 |  |
| 6 | -83.74 | 4 | air |  |
| 7 | -900 | 9 | 1.49305 / 55 | asphere |
| 8 | -500 | 43.3 | air | asphere |
| 9 | -35.5 | 4 | 1.49305 / 55 | asphere |
| 10 | infinity | 10 | 1.407 | cooling liquid |
| 11 | infinity | 8.3 | 1.537 | tube glass |
| 12 | infinity | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.46377 | -2.3284E-07 | 1.7816E-11 | 2.8656E-14 | -1.4324E-17 |
| 2 | 47.919 | 2.347E-07 | 2.1182E-11 | 3.3906E-14 | -3.5796E-17 |
| 3 | 41.1344 | -1.4227E-06 | -1.7688E-10 | -1.0512E-13 | 5.7144E-17 |
| 4 | -18.61 | -3.3506E-07 | -1.5983E-10 | 9.2028E-14 | 3.8715E-17 |
| 7 | 129.51 | -1.66725E-07 | -2.6806E-10 | 5.5037E-15 | -1.9133E-17 |
| 8 | 67.759 | -6.9005E-08 | -2.5787E-10 | -4.824E-15 | -9.6384E-18 |
| 9 | -3.5939 | -5.9179E-06 | 2.6059E-09 | -1.0747E-12 | 1.5484E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 95.15 | mm | 0.381 | printed | embodiment 10 in text.md |
| magnification | magnification |  | -0.11764 |  | 0.000471 | printed | embodiment 10 in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 10 is missing in the text. A flat surface gives the printed focal length.
- The r^8 term of surface 9 is printed as -1.07470e-2, with a digit of the exponent lost. It is
  -1.0747e-12.
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
