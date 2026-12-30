# Projection lens with an image inside, 25 elements, -11.13 mm, f/2.19

- lens: US12007678B2/example-6
- source: US12007678B2
- example: Example 6, in text.md
- type: projection lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -11.13
- f_number: 2.19
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Seiko Epson from the patent "Projection system and
projector with first optical system and second optical system". It has 25 elements with 4 aspheric
surfaces. The focal length is -11.13 mm at f/2.19.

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
| 1 | -151.216 | 7.5 | 1.50919 / 56.32 | asphere |
| 2 | 153.293 | 15.72 | air | asphere |
| 3 | 108.025 | 3.9 | 1.83481 / 42.74 |  |
| 4 | 42.921 | 19.9 | air |  |
| 5 | 168.868 | 3.22 | 1.83481 / 42.74 |  |
| 6 | 39.852 | 21.49 | air |  |
| 7 | -67.489 | 2.83 | 1.497 / 81.61 |  |
| 8 | 126.699 | 31.9 | air |  |
| 9 | 343.987 | 9.93 | 1.883 / 40.81 |  |
| 10 | -116.697 | 0.1 | air |  |
| 11 | 140.347 | 8.59 | 1.883 / 40.81 |  |
| 12 | 3508.367 | 66.83 | air |  |
| 13 | 102.056 | 9.46 | 1.618 / 63.40 |  |
| 14 | -64.597 | 7.44 | air |  |
| 15 | -46.48 | 2 | 1.738 / 32.33 |  |
| 16 | 159.924 | 3.9 | air |  |
| 17 | -121.775 | 2.07 | 1.86966 / 20.02 |  |
| 18 | 168.975 | 2.97 | air |  |
| 19 | 348.285 | 15.02 | 1.497 / 81.61 |  |
| 20 | -49.724 | 4.8 | air |  |
| 21 | 322.067 | 13.16 | 1.437 / 95.10 |  |
| 22 | -71.04 | 1 | air |  |
| 23 | -184.194 | 6 | 1.437 / 95.10 |  |
| 24 | -96.985 | 0.76 | air |  |
| 25 | 4032.64 | 8.09 | 1.58699 / 59.48 | asphere |
| 26 | -119.835 | 164.62 | air | asphere |
| 27 | infinity | 13.3 | 1.83481 / 42.72 |  |
| 28 | -136.631 | 36.31 | air |  |
| 29 | -174.092 | 7.61 | 1.738 / 32.33 |  |
| 30 | 147.396 | 9.28 | air |  |
| 31 | -456.45 | 10.97 | 1.83481 / 42.72 |  |
| 32 | -93.496 | 59.77 | air |  |
| 33 | -115.396 | 9.34 | 1.437 / 95.10 |  |
| 34 | -76.118 | 113.25 | air |  |
| 35 | infinity | 28.94 | air | stop |
| 36 | -2435.763 | 4.33 | 1.48749 / 70.24 |  |
| 37 | -222.318 | 11.94 | air |  |
| 38 | 132.168 | 11.25 | 1.437 / 95.10 |  |
| 39 | -80.428 | 4.16 | air |  |
| 40 | -72.753 | 2.01 | 1.738 / 32.33 |  |
| 41 | 746.257 | 7.81 | air |  |
| 42 | 57.145 | 11.75 | 1.437 / 95.10 |  |
| 43 | -364.451 | 0.46 | air |  |
| 44 | -282.772 | 4.79 | 1.738 / 32.33 |  |
| 45 | 69.14 | 11.37 | air |  |
| 46 | 526.612 | 7.75 | 1.437 / 95.10 |  |
| 47 | -139.459 | 10.85 | air |  |
| 48 | 205.826 | 4.11 | 1.86966 / 20.02 |  |
| 49 | 1005.913 | 15.95 | air |  |
| 50 | -508.165 | 6.8 | 1.86966 / 20.02 |  |
| 51 | -115.32 | 15 | air |  |
| 52 | infinity | 70 | 1.5168 / 64.20 | plane plate |
| 53 | infinity | 33.98 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -113.4845 | 1.365646E-04 | -6.427818E-07 | -1.558146E-08 | 1.019665E-10 | 2.648913E-12 | -1.81596E-14 | -7.223763E-17 | 1.847902E-19 | 5.023282E-22 | -5.656668E-23 | 1.14777E-24 | 1.397413E-26 | -1.426149E-28 | 6.818235E-31 | -1.114623E-32 | 8.721165E-35 | 0 |
| 2 | 1.9368 | 1.860301E-04 | -5.408699E-07 | -2.181796E-08 | -1.781881E-10 | 7.064061E-13 | 9.978711E-15 | 9.847036E-16 | -3.622483E-18 | 1.020015E-19 | -2.949407E-21 | -3.428805E-23 | 1.6668E-25 | 1.035956E-26 | -5.880761E-29 | -1.180453E-31 | -1.677796E-34 | 0 |
| 25 | 0 | 0 | 2.452111E-06 | 0 | -2.337038E-09 | 0 | -5.625725E-13 | 0 | 1.121373E-15 | 0 | -1.570682E-18 | 0 | 1.095277E-21 | 0 | -1.721461E-25 | 0 | -4.271688E-29 | 4.227161E-33 |
| 26 | 0 | 0 | 4.477898E-06 | 0 | -2.779232E-09 | 0 | -2.518025E-13 | 0 | 1.229363E-16 | 0 | 7.790074E-21 | 0 | 1.234944E-22 | 0 | 2.426206E-26 | 0 | -4.054337E-29 | 6.07988E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -11.13 | mm | 0.0445 | printed | Table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
