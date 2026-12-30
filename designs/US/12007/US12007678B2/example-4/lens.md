# Projection lens with an image inside, 25 elements, -11.1 mm, f/2.23

- lens: US12007678B2/example-4
- source: US12007678B2
- example: Example 4, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -11.1
- f_number: 2.23
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Seiko Epson from the patent "Projection system and
projector with first optical system and second optical system". It has 25 elements with 4 aspheric
surfaces. The focal length is -11.1 mm at f/2.23.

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
| 1 | -160.995 | 7.67 | 1.50919 / 56.32 | asphere |
| 2 | 153.518 | 15.67 | air | asphere |
| 3 | 108.418 | 3.91 | 1.83481 / 42.74 |  |
| 4 | 43.363 | 19.45 | air |  |
| 5 | 169.564 | 3.27 | 1.83481 / 42.74 |  |
| 6 | 40.332 | 21.92 | air |  |
| 7 | -67.728 | 2.86 | 1.497 / 81.61 |  |
| 8 | 127.478 | 31.94 | air |  |
| 9 | 346.143 | 10.63 | 1.883 / 40.81 |  |
| 10 | -116.37 | 0.1 | air |  |
| 11 | 138.604 | 9.63 | 1.883 / 40.81 |  |
| 12 | 1455.342 | 66.75 | air |  |
| 13 | 102.04 | 9.79 | 1.618 / 63.40 |  |
| 14 | -64.598 | 7.64 | air |  |
| 15 | -46.672 | 2.17 | 1.738 / 32.33 |  |
| 16 | 165.292 | 4.13 | air |  |
| 17 | -121.882 | 2.89 | 1.86966 / 20.02 |  |
| 18 | 171.254 | 2.9 | air |  |
| 19 | 321.653 | 14.39 | 1.497 / 81.61 |  |
| 20 | -50.482 | 3.66 | air |  |
| 21 | 299.58 | 13.98 | 1.437 / 95.10 |  |
| 22 | -71.074 | 2.16 | air |  |
| 23 | -182.412 | 6.72 | 1.437 / 95.10 |  |
| 24 | -97.468 | 1.85 | air |  |
| 25 | -4153.025 | 8.09 | 1.58699 / 59.48 | asphere |
| 26 | -123.877 | 162.01 | air | asphere |
| 27 | infinity | 13.47 | 1.83481 / 42.72 |  |
| 28 | -136.754 | 37.8 | air |  |
| 29 | -179.259 | 4.96 | 1.738 / 32.33 |  |
| 30 | 148.296 | 9.59 | air |  |
| 31 | -506.982 | 11.42 | 1.83481 / 42.72 |  |
| 32 | -95.893 | 53.24 | air |  |
| 33 | -111.382 | 5.34 | 1.437 / 95.10 |  |
| 34 | -76.097 | 113.91 | air |  |
| 35 | infinity | 33.67 | air | stop |
| 36 | 276.676 | 5.88 | 1.48749 / 70.24 |  |
| 37 | -125.639 | 1.01 | air |  |
| 38 | 336.958 | 6.8 | 1.437 / 95.10 |  |
| 39 | -81.242 | 3.84 | air |  |
| 40 | -69.628 | 2.09 | 1.738 / 32.33 |  |
| 41 | 389.006 | 16.04 | air |  |
| 42 | 56.293 | 12.88 | 1.437 / 95.10 |  |
| 43 | -436.037 | 0.69 | air |  |
| 44 | -273.783 | 3.5 | 1.738 / 32.33 |  |
| 45 | 69.077 | 11 | air |  |
| 46 | 431.517 | 7.68 | 1.437 / 95.10 |  |
| 47 | -153.342 | 5.78 | air |  |
| 48 | 193.157 | 5.1 | 1.86966 / 20.02 |  |
| 49 | 1328.802 | 15.91 | air |  |
| 50 | -518.2 | 7.02 | 1.86966 / 20.02 |  |
| 51 | -114.172 | 15 | air |  |
| 52 | infinity | 70 | 1.5168 / 64.20 | plane plate |
| 53 | infinity | 30.17 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -119.1883 | 1.369435E-04 | -6.417622E-07 | -1.559801E-08 | 1.013066E-10 | 2.644644E-12 | -1.814145E-14 | -7.209171E-17 | 1.917689E-19 | 5.498971E-22 | -5.581196E-23 | 1.147253E-24 | 1.389968E-26 | -1.433909E-28 | 6.646756E-31 | -1.13898E-32 | 8.335797E-35 | 0 |
| 2 | 1.916 | 1.86184E-04 | -5.411199E-07 | -2.18649E-08 | -1.785149E-10 | 6.981191E-13 | 9.789075E-15 | 9.838815E-16 | -3.633544E-18 | 1.017929E-19 | -2.945517E-21 | -3.426776E-23 | 1.667164E-25 | 1.03699E-26 | -5.86636E-29 | -1.131038E-31 | -9.816995E-35 | 0 |
| 25 | 0 | 0 | 2.494645E-06 | 0 | -2.343693E-09 | 0 | -5.687602E-13 | 0 | 1.119673E-15 | 0 | -1.570825E-18 | 0 | 1.095639E-21 | 0 | -1.717624E-25 | 0 | -4.243686E-29 | 4.368049E-33 |
| 26 | 0 | 0 | 4.454144E-06 | 0 | -2.770878E-09 | 0 | -2.476486E-13 | 0 | 1.232995E-16 | 0 | 6.907288E-21 | 0 | 1.22755E-22 | 0 | 2.407175E-26 | 0 | -4.047153E-29 | 6.352225E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -11.1 | mm | 0.0444 | printed | Table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
