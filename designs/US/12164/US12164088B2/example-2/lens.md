# Projection lens with an image inside, 23 elements, 4.62 mm, f/2.4

- lens: US12164088B2/example-2
- source: US12164088B2
- example: Example 2, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.62
- f_number: 2.4
- half_field_deg: 73
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Projection lens and projection
apparatus". It has 23 elements with 4 aspheric surfaces. The focal length is 4.62 mm at f/2.4, with
a half field of 73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 695 from surface 1.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.6558 | 2.0009 | 1.804 / 46.53 |  |
| 2 | 26.7859 | 3.8927 | air |  |
| 3 | infinity | 2.0006 | 1.58313 / 59.46 | asphere |
| 4 | 25 | 2.9534 | air | asphere |
| 5 | 24.8954 | 1.2 | 1.84666 / 23.78 |  |
| 6 | 17.5232 | 4.9883 | air |  |
| 7 | 33.8183 | 1.1 | 1.7725 / 49.60 |  |
| 8 | 12.4414 | 13.7947 | air |  |
| 9 | -18.4767 | 1.801 | 1.48749 / 70.44 |  |
| 10 | -46.344 | 2.1271 | air |  |
| 11 | -16.9385 | 5.137 | 1.51742 / 52.43 |  |
| 12 | -20.7967 | 2.2473 | air |  |
| 13 | 92.1846 | 7.955 | 1.8061 / 33.27 |  |
| 14 | -70.3842 | 2.6404 | air |  |
| 15 | 98.6798 | 3.0261 | 1.744 / 44.79 |  |
| 16 | -107.055 | 35.2385 | air |  |
| 17 | 34.877 | 12.9637 | 1.497 / 81.54 |  |
| 18 | -24.7742 | 1.3015 | 1.84666 / 23.78 |  |
| 19 | 100.9716 | 0.1009 | air |  |
| 20 | 47.2892 | 1.2923 | 1.84666 / 23.78 |  |
| 21 | 28.35 | 17.0099 | 1.497 / 81.54 |  |
| 22 | -33.9899 | 7.3827 | air |  |
| 23 | -33.8218 | 3.1385 | 1.58313 / 59.46 | asphere |
| 24 | -28.4897 | 13.2416 | air | asphere |
| 25 | 68.5842 | 9.6362 | 1.80518 / 25.45 |  |
| 26 | -170.2587 | 102.6629 | air |  |
| 27 | 48.2591 | 1.5009 | 1.84666 / 23.78 |  |
| 28 | 25.3007 | 7.0382 | 1.801 / 34.97 |  |
| 29 | -19502.0153 | 18.835 | air |  |
| 30 | 144.3395 | 0.9231 | 1.84666 / 23.78 |  |
| 31 | 24.6861 | 7.9878 | 1.5168 / 64.20 |  |
| 32 | -99.0039 | 1.4813 | air |  |
| 33 | 63.2507 | 2.5191 | 1.80518 / 25.46 |  |
| 34 | -395.906 | 0.0007 | air |  |
| 35 | infinity | 14.5302 | air | stop |
| 36 | -21.2319 | 0.9231 | 1.7725 / 49.60 |  |
| 37 | 23.3661 | 5.6939 | 1.497 / 81.54 |  |
| 38 | -34.8472 | 4.5056 | air |  |
| 39 | 122.9483 | 7.9055 | 1.497 / 81.54 |  |
| 40 | -23.1962 | 2.001 | air |  |
| 41 | 128.7322 | 3.3417 | 1.84666 / 23.78 |  |
| 42 | -155.9381 | 12.7168 | air |  |
| 43 | infinity | 26.05 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.51378427E-03 | -3.61871436E-04 | 3.715163E-05 | 1.41382704E-06 | -4.03837108E-07 | 1.34412126E-08 | 1.11154356E-09 | -8.1850055E-11 | -4.75118567E-13 | 1.81585701E-13 | -3.14725898E-15 | -1.8433955E-16 | 6.4358772E-18 | 6.18536633E-20 | -4.98967358E-21 | 2.64209286E-23 | 1.4249557E-24 | -1.79884261E-26 |
| 4 | -1.382489973 | 1.70244598E-03 | -4.43533947E-04 | 4.2886253E-05 | 1.21555372E-06 | -2.33368229E-07 | -5.51855328E-09 | 9.56497853E-10 | 6.33822558E-12 | -2.0058595E-12 | -3.29684336E-15 | 2.46802302E-15 | 5.61820615E-18 | -1.80959461E-18 | -1.14719399E-20 | 7.26398179E-22 | 9.60785829E-24 | -1.24097518E-25 | -2.75717433E-27 |
| 23 | -1.609647592 | 0 | 1.19723221E-04 | -1.99294195E-05 | 1.59015148E-06 | 1.12868492E-07 | -1.66550291E-08 | -6.59960378E-10 | 8.9534527E-11 | 3.65764664E-12 | -2.83075045E-13 | -2.09154199E-14 | 8.82866412E-16 | 6.8137631E-17 | -2.50312018E-18 | -1.04036978E-19 | 3.95321631E-21 | 5.93757552E-23 | -2.39677872E-24 |
| 24 | -2.0987519 | 0 | 1.13999407E-04 | -1.20436023E-05 | -7.41112754E-08 | 2.46750913E-07 | -1.08920546E-08 | -2.04405344E-09 | 1.24695182E-10 | 8.18678311E-12 | -6.0766441E-13 | -1.87735801E-14 | 1.65482394E-15 | 2.5537309E-17 | -2.65966284E-18 | -1.9010043E-20 | 2.36747747E-21 | 5.78115416E-24 | -8.98666077E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 4.62 | mm | 0.0185 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Printed with a fault: "2.3.78" is read as 23.78.
- Printed with a fault: "0.92.31" is read as 0.9231.
- Printed with a fault: "1.1972.3221E-04" is read as 1.19723221E-04.
- The table was read by an AI from the text of the patent and traced before it was taken.
