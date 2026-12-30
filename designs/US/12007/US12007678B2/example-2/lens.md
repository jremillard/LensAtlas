# Projection lens with an image inside, 25 elements, -11.2 mm, f/2.18

- lens: US12007678B2/example-2
- source: US12007678B2
- example: Example 2, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -11.2
- f_number: 2.18
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Seiko Epson from the patent "Projection system and
projector with first optical system and second optical system". It has 25 elements with 4 aspheric
surfaces. The focal length is -11.2 mm at f/2.18.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1507 from surface 1.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -153.996 | 7.51 | 1.50919 / 56.32 | asphere |
| 2 | 153.44 | 15.78 | air | asphere |
| 3 | 107.793 | 3.88 | 1.83481 / 42.74 |  |
| 4 | 42.998 | 19.54 | air |  |
| 5 | 167.979 | 3.22 | 1.83481 / 42.74 |  |
| 6 | 40.048 | 21.41 | air |  |
| 7 | -68.393 | 2.82 | 1.497 / 81.61 |  |
| 8 | 127.486 | 31.9 | air |  |
| 9 | 346.058 | 10.06 | 1.883 / 40.81 |  |
| 10 | -116.085 | 0.1 | air |  |
| 11 | 137.988 | 8.99 | 1.883 / 40.81 |  |
| 12 | 1464.12 | 67.15 | air |  |
| 13 | 102.238 | 9.59 | 1.618 / 63.40 |  |
| 14 | -64.371 | 7.63 | air |  |
| 15 | -46.726 | 2.04 | 1.738 / 32.33 |  |
| 16 | 163.998 | 3.88 | air |  |
| 17 | -123.716 | 2.8 | 1.86966 / 20.02 |  |
| 18 | 170.976 | 2.89 | air |  |
| 19 | 332.539 | 14.72 | 1.497 / 81.61 |  |
| 20 | -49.826 | 3.22 | air |  |
| 21 | 319.315 | 13.01 | 1.437 / 95.10 |  |
| 22 | -70.425 | 0.68 | air |  |
| 23 | -191.676 | 5.04 | 1.437 / 95.10 |  |
| 24 | -98.381 | 1.48 | air |  |
| 25 | 8568.373 | 7.65 | 1.58699 / 59.48 | asphere |
| 26 | -122.534 | 162.17 | air | asphere |
| 27 | 430.821 | 14.25 | 1.83481 / 42.72 |  |
| 28 | -164.971 | 33.65 | air |  |
| 29 | -165.73 | 31.65 | 1.738 / 32.33 |  |
| 30 | 143.231 | 9.42 | air |  |
| 31 | -430.942 | 10.34 | 1.83481 / 42.72 |  |
| 32 | -94.983 | 64.48 | air |  |
| 33 | -111.766 | 7.61 | 1.437 / 95.10 |  |
| 34 | -76.456 | 109.98 | air |  |
| 35 | infinity | 22.37 | air | stop |
| 36 | 1322.721 | 3.23 | 1.48749 / 70.24 |  |
| 37 | -299.687 | 15.17 | air |  |
| 38 | 142.225 | 14.64 | 1.437 / 95.10 |  |
| 39 | -79.014 | 3.63 | air |  |
| 40 | -72.956 | 2 | 1.738 / 32.33 |  |
| 41 | 638.307 | 9.06 | air |  |
| 42 | 56.755 | 11.15 | 1.437 / 95.10 |  |
| 43 | -393.855 | 0.57 | air |  |
| 44 | -278.905 | 2 | 1.738 / 32.33 |  |
| 45 | 69.544 | 11.7 | air |  |
| 46 | 499.711 | 7.65 | 1.437 / 95.10 |  |
| 47 | -136.644 | 8.98 | air |  |
| 48 | 208.064 | 4 | 1.86966 / 20.02 |  |
| 49 | 963.214 | 20.52 | air |  |
| 50 | -493.726 | 6.78 | 1.86966 / 20.02 |  |
| 51 | -115.091 | 15 | air |  |
| 52 | infinity | 70 | 1.5168 / 64.20 | plane plate |
| 53 | infinity | 38.86 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -120.6838 | 1.3709E-04 | -6.395981E-07 | -1.554154E-08 | 1.017167E-10 | 2.651309E-12 | -1.811654E-14 | -7.159675E-17 | 1.817588E-19 | 5.459378E-22 | -5.603592E-23 | 1.160333E-24 | 1.413026E-26 | -1.409958E-28 | 6.94063E-31 | -1.112583E-32 | 8.652139E-35 | 0 |
| 2 | 1.9306 | 1.860304E-04 | -5.394286E-07 | -2.181641E-08 | -1.783394E-10 | 7.049241E-13 | 9.953124E-15 | 9.846407E-16 | -3.622593E-18 | 1.018807E-19 | -2.947412E-21 | -3.429782E-23 | 1.665889E-25 | 1.036376E-26 | -5.873154E-29 | -1.202604E-31 | -1.454433E-34 | 0 |
| 25 | 0 | 0 | 2.415001E-06 | 0 | -2.351079E-09 | 0 | -5.621732E-13 | 0 | 1.123939E-15 | 0 | -1.56919E-18 | 0 | 1.096247E-21 | 0 | -1.714836E-25 | 0 | -4.201806E-29 | 5.103806E-33 |
| 26 | 0 | 0 | 4.510063E-06 | 0 | -2.766601E-09 | 0 | -2.494474E-13 | 0 | 1.231342E-16 | 0 | 8.168097E-21 | 0 | 1.2427E-22 | 0 | 2.505676E-26 | 0 | -3.980853E-29 | 6.551791E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -11.2 | mm | 0.0448 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
