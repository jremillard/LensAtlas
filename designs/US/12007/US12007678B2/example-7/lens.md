# Projection lens with an image inside, 25 elements, -11.17 mm, f/2.18

- lens: US12007678B2/example-7
- source: US12007678B2
- example: Example 7, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -11.17
- f_number: 2.18
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Seiko Epson from the patent "Projection system and
projector with first optical system and second optical system". It has 25 elements with 4 aspheric
surfaces. The focal length is -11.17 mm at f/2.18.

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
| 1 | -152.761 | 7.53 | 1.50919 / 56.32 | asphere |
| 2 | 153.34 | 15.73 | air | asphere |
| 3 | 107.614 | 3.91 | 1.83481 / 42.74 |  |
| 4 | 42.974 | 19.69 | air |  |
| 5 | 170.226 | 3.25 | 1.83481 / 42.74 |  |
| 6 | 40.134 | 21.88 | air |  |
| 7 | -68.478 | 2.85 | 1.497 / 81.61 |  |
| 8 | 128.472 | 32.02 | air |  |
| 9 | 341.55 | 10.27 | 1.883 / 40.81 |  |
| 10 | -115.972 | 0.1 | air |  |
| 11 | 138.435 | 8.87 | 1.883 / 40.81 |  |
| 12 | 1453.52 | 66.6 | air |  |
| 13 | 102.41 | 9.57 | 1.618 / 63.40 |  |
| 14 | -64.511 | 7.61 | air |  |
| 15 | -46.821 | 2 | 1.738 / 32.33 |  |
| 16 | 157.917 | 3.78 | air |  |
| 17 | -123.688 | 2.04 | 1.86966 / 20.02 |  |
| 18 | 170.819 | 3.13 | air |  |
| 19 | 336.96 | 14.98 | 1.497 / 81.61 |  |
| 20 | -50.026 | 4.24 | air |  |
| 21 | 307.69 | 12.87 | 1.437 / 95.10 |  |
| 22 | -71.808 | 0.99 | air |  |
| 23 | -193.124 | 4.83 | 1.437 / 95.10 |  |
| 24 | -99.852 | 0.2 | air |  |
| 25 | 2650.369 | 7.51 | 1.58699 / 59.48 | asphere |
| 26 | -123.204 | 164.81 | air | asphere |
| 27 | infinity | 13.12 | 1.83481 / 42.72 |  |
| 28 | -136.592 | 38.64 | air |  |
| 29 | -174.72 | 14.31 | 1.738 / 32.33 |  |
| 30 | 147.141 | 9.24 | air |  |
| 31 | -480.954 | 11.07 | 1.83481 / 42.72 |  |
| 32 | -93.508 | 62.52 | air |  |
| 33 | -115.734 | 8.71 | 1.437 / 95.10 |  |
| 34 | -75.896 | 113.2 | air |  |
| 35 | infinity | 32.69 | air | stop |
| 36 | -1532.789 | 7.92 | 1.48749 / 70.24 |  |
| 37 | -253.423 | 1 | air |  |
| 38 | 131.051 | 16.29 | 1.437 / 95.10 |  |
| 39 | -79.321 | 4.06 | air |  |
| 40 | -70.652 | 2.01 | 1.738 / 32.33 |  |
| 41 | 703.598 | 7 | air |  |
| 42 | 57.077 | 11.82 | 1.437 / 95.10 |  |
| 43 | -386.993 | 0.83 | air |  |
| 44 | -276.142 | 4.22 | 1.738 / 32.33 |  |
| 45 | 69.348 | 13.49 | air |  |
| 46 | 538.642 | 10.53 | 1.437 / 95.10 |  |
| 47 | -146.704 | 3.91 | air |  |
| 48 | 203.21 | 15.09 | 1.85451 / 25.15 |  |
| 49 | 497.451 | 5.01 | air |  |
| 50 | -1187.71 | 15.41 | 1.86966 / 20.02 |  |
| 51 | -115.497 | 15 | air |  |
| 52 | infinity | 70 | 1.5168 / 64.20 | plane plate |
| 53 | infinity | 41.56 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -114.9751 | 1.367549E-04 | -6.436623E-07 | -1.559885E-08 | 1.018E-10 | 2.649989E-12 | -1.813482E-14 | -7.222037E-17 | 1.882934E-19 | 5.303331E-22 | -5.619013E-23 | 1.144556E-24 | 1.399817E-26 | -1.42999E-28 | 6.810748E-31 | -1.122062E-32 | 8.544183E-35 | 0 |
| 2 | 1.9329 | 1.861171E-04 | -5.405512E-07 | -2.182088E-08 | -1.781974E-10 | 7.089035E-13 | 1.001667E-14 | 9.857217E-16 | -3.616643E-18 | 1.021554E-19 | -2.945579E-21 | -3.428363E-23 | 1.665779E-25 | 1.036005E-26 | -5.887774E-29 | -1.198372E-31 | -2.068852E-34 | 0 |
| 25 | 0 | 0 | 2.429166E-06 | 0 | -2.341389E-09 | 0 | -5.612907E-13 | 0 | 1.122402E-15 | 0 | -1.570154E-18 | 0 | 1.095334E-21 | 0 | -1.721408E-25 | 0 | -4.252996E-29 | 4.690821E-33 |
| 26 | 0 | 0 | 4.492833E-06 | 0 | -2.777026E-09 | 0 | -2.525855E-13 | 0 | 1.226244E-16 | 0 | 7.684732E-21 | 0 | 1.240795E-22 | 0 | 2.482614E-26 | 0 | -4.008319E-29 | 6.223394E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -11.17 | mm | 0.0447 | printed | Table 20 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
