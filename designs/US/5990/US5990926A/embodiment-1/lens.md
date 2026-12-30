# Lithography lens for 248 nm, NA 0.6, embodiment 1

- lens: US5990926A/embodiment-1
- source: US5990926A
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection lens systems for excimer laser exposure lithography". All lenses are quartz
glass, a few surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 12.5 | 1.508379 |  |
| 2 | 275.7235 | 11.259232 | air |  |
| 3 | 884.46683 | 22.057588 | 1.508379 |  |
| 4 | -298.8222 | 0.5 | air |  |
| 5 | 387.03159 | 22.911789 | 1.508379 |  |
| 6 | -525.73388 | 0.5 | air |  |
| 7 | 263.75815 | 29.355164 | 1.508379 |  |
| 8 | -320.49696 | 0.5 | air |  |
| 9 | 192.21338 | 34.362235 | 1.508379 |  |
| 10 | 93.42915 | 22.114026 | air |  |
| 11 | -253.40304 | 12.5 | 1.508379 |  |
| 12 | 114.31808 | 23.743688 | air |  |
| 13 | -117.7597 | 12.5 | 1.508379 |  |
| 14 | 366.01025 | 54.935541 | air |  |
| 15 | infinity | 37.536384 | 1.508379 |  |
| 16 | -158.67617 | 0.5 | air |  |
| 17 | 429.33088 | 33.933808 | 1.508379 |  |
| 18 | -367.97582 | 0.5 | air |  |
| 19 | 207.00263 | 32.519968 | 1.508379 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | 129.90781 | 43.643055 | 1.508379 |  |
| 22 | 91.35068 | 32.846197 | air |  |
| 23 | -260.87373 | 12.5 | 1.508379 |  |
| 24 | 142.2791 | 29.387391 | air |  |
| 25 | -113.6008 | 12.5 | 1.508379 | asphere |
| 26 | 530.599 | 24.515711 | air |  |
| 27 | 1935.66547 | 31.747563 | 1.508379 |  |
| 28 | -173.17583 | 16.5 | air |  |
| 29 | infinity | 38.98659 | air | stop |
| 30 | 421.00067 | 36.649347 | 1.508379 |  |
| 31 | -327.26147 | 18.608238 | air |  |
| 32 | 235.06004 | 32.331992 | 1.508379 |  |
| 33 | infinity | 0.587552 | air |  |
| 34 | 132.55016 | 43.010191 | 1.508379 |  |
| 35 | 619.58547 | 11.961767 | air | asphere |
| 36 | -835.98582 | 18.268121 | 1.508379 |  |
| 37 | 490.79983 | 54.097869 | air |  |
| 38 | 69.29137 | 38.064994 | 1.508379 |  |
| 39 | 143.88553 | 4.814053 | air | asphere |
| 40 | -2878.82771 | 18.750127 | 1.508379 |  |
| 41 | infinity | 15 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | -0.453906 | 0 | 5.21714E-13 | 1.28283E-17 | -4.842E-22 |
| 35 | 14.248763 | 0 | -1.68187E-12 | 1.58318E-17 | -8.2974E-22 |
| 39 | 5.450839 | 0 | -2.81775E-11 | -1.20797E-14 | -2.57094E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: the image field has a diameter of 26.45 mm.
- With NA 0.6 the path difference on the axis is 0.014 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
