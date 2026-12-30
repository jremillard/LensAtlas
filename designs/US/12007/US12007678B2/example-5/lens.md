# Projection lens with an image inside, 25 elements, -11.2 mm, f/2.18

- lens: US12007678B2/example-5
- source: US12007678B2
- example: Example 5, in text.md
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
| 1 | -152.115 | 7.53 | 1.50919 / 56.32 | asphere |
| 2 | 153.36 | 15.7 | air | asphere |
| 3 | 108.435 | 3.87 | 1.83481 / 42.74 |  |
| 4 | 42.849 | 19.53 | air |  |
| 5 | 172.104 | 3.22 | 1.83481 / 42.74 |  |
| 6 | 40.005 | 21.62 | air |  |
| 7 | -68.348 | 2.83 | 1.497 / 81.61 |  |
| 8 | 124.144 | 32 | air |  |
| 9 | 332.406 | 10.39 | 1.883 / 40.81 |  |
| 10 | -116.928 | 0.97 | air |  |
| 11 | 138.163 | 9.99 | 1.883 / 40.81 |  |
| 12 | 1450.712 | 67.17 | air |  |
| 13 | 97.555 | 9.58 | 1.618 / 63.40 |  |
| 14 | -66.291 | 7.68 | air |  |
| 15 | -47.461 | 2.02 | 1.738 / 32.33 |  |
| 16 | 155.249 | 5.11 | air |  |
| 17 | -121.645 | 2.97 | 1.86966 / 20.02 |  |
| 18 | 170.284 | 2.75 | air |  |
| 19 | 319.724 | 14.33 | 1.497 / 81.61 |  |
| 20 | -49.9 | 3.05 | air |  |
| 21 | 309.581 | 12.72 | 1.437 / 95.10 |  |
| 22 | -71.125 | 1.11 | air |  |
| 23 | -180.458 | 4.88 | 1.437 / 95.10 |  |
| 24 | -95.386 | 0.53 | air |  |
| 25 | 6071.656 | 7.73 | 1.58699 / 59.48 | asphere |
| 26 | -123.491 | 164.97 | air | asphere |
| 27 | infinity | 13.42 | 1.83481 / 42.72 |  |
| 28 | -136.491 | 40.23 | air |  |
| 29 | -177.886 | 20.4 | 1.738 / 32.33 |  |
| 30 | 146.429 | 9.22 | air |  |
| 31 | -485.77 | 10.97 | 1.83481 / 42.72 |  |
| 32 | -94.134 | 62.51 | air |  |
| 33 | -114.287 | 9.71 | 1.437 / 95.10 |  |
| 34 | -76.106 | 114.06 | air |  |
| 35 | infinity | 23.62 | air | stop |
| 36 | -2635.832 | 3.94 | 1.48749 / 70.24 |  |
| 37 | -223.849 | 5.5 | air |  |
| 38 | 160.049 | 9.37 | 1.437 / 95.10 |  |
| 39 | -77.491 | 3.6 | air |  |
| 40 | -71.168 | 2 | 1.738 / 32.33 |  |
| 41 | 468.419 | 11.22 | air |  |
| 42 | 56.343 | 11.11 | 1.437 / 95.10 |  |
| 43 | -372.164 | 0.54 | air |  |
| 44 | -270.785 | 2.88 | 1.738 / 32.33 |  |
| 45 | 68.948 | 10.99 | air |  |
| 46 | 396.788 | 6.96 | 1.437 / 95.10 |  |
| 47 | -134.491 | 7.69 | air |  |
| 48 | 203.79 | 4.27 | 1.86966 / 20.02 |  |
| 49 | 906.718 | 23.91 | air |  |
| 50 | -471.539 | 7.63 | 1.86966 / 20.02 |  |
| 51 | -113.447 | 15 | air |  |
| 52 | infinity | 70 | 1.5168 / 64.20 | plane plate |
| 53 | infinity | 45 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -119.4491 | 1.365299E-04 | -6.436096E-07 | -1.560324E-08 | 1.021146E-10 | 2.651793E-12 | -1.812828E-14 | -7.202431E-17 | 1.944362E-19 | 5.001509E-22 | -5.60595E-23 | 1.156948E-24 | 1.395159E-26 | -1.442562E-28 | 6.680577E-31 | -1.137045E-32 | 8.295887E-35 | 0 |
| 2 | 1.9425 | 1.864329E-04 | -5.398429E-07 | -2.185322E-08 | -1.787108E-10 | 6.940895E-13 | 9.757488E-15 | 9.814859E-16 | -3.657555E-18 | 1.015151E-19 | -2.953251E-21 | -3.435002E-23 | 1.661758E-25 | 1.037122E-26 | -5.860167E-29 | -1.102597E-31 | 1.417173E-35 | 0 |
| 25 | 0 | 0 | 2.421442E-06 | 0 | -2.340972E-09 | 0 | -5.625175E-13 | 0 | 1.121958E-15 | 0 | -1.570027E-18 | 0 | 1.095857E-21 | 0 | -1.714197E-25 | 0 | -4.18093E-29 | 5.30374E-33 |
| 26 | 0 | 0 | 4.516746E-06 | 0 | -2.774087E-09 | 0 | -2.528468E-13 | 0 | 1.235647E-16 | 0 | 8.390623E-21 | 0 | 1.243009E-22 | 0 | 2.51207E-26 | 0 | -3.980066E-29 | 6.553663E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -11.2 | mm | 0.0448 | printed | Table 14 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
