# Zoom projection lens, 4 elements, 21.1343 to 23.0025 mm, f/2.64 to 2.75

- lens: US8520315B2/example-1
- source: US8520315B2
- example: Example 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.1343 to 23.0025
- f_number: 2.64 to 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Asia Optical from the patent "Zoom projection lens". It has 4 elements
with 4 aspheric surfaces. The focal length is 21.1343 to 23.0025 mm at f/2.64 to 2.75. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 |
|---|---|---|---|---|---|
| 1 | 21.1343 | 2.64 | not given | 29.91543 | 25.432 |
| 2 | 22.1594 | 2.7 | not given | 27.527784 | 26.074 |
| 3 | 23.0025 | 2.75 | not given | 25.723793 | 26.602 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.85 | 4.87 | 1.52467 / 56.40 | asphere |
| 2 | 7.46 | d2 | air | asphere |
| 3 | 19.74 | 4 | 1.772499 / 49.60 |  |
| 4 | infinity | 10.38 | air |  |
| 5 | -12.26 | 0.6 | 1.846659 / 23.78 | stop |
| 6 | 64.27 | 0.24 | air |  |
| 7 | 28 | 6.05 | 1.80191 / 40.89 | asphere |
| 8 | -14.25 | d8 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.20743 | -7.25E-05 | -2.38E-07 | 2.51E-09 | -5.24E-12 | -1.97E-14 | 1.13E-16 | -1.53E-19 |
| 2 | -0.75808 | -1.8E-04 | -7.23E-07 | 4.68E-09 | 4.5E-11 | -8.74E-13 | 4.77E-15 | -9.42E-18 |
| 7 | -16.211 | 1.09E-04 | -3.25E-08 | 5.79E-08 | -1.16E-09 | 1.08E-11 | 0 | 0 |
| 8 | -5.26565 | -1.4E-04 | 2.42E-06 | -7.46E-11 | 1.44E-12 | 4.69E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.1343 | mm | 0.0845 | printed | Table 1 |
| f_2 | focal length | position 2 | 22.1594 | mm | 0.0886 | printed | Table 1 |
| f_3 | focal length | position 3 | 23.0025 | mm | 0.092 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop between the second and the third lens, without a distance.
  It is taken at the front surface of the third lens; with it the traced picture is sharp at every
  position.
- The patent prints 21 from the last lens to the display, the same for all positions; it is not told
  whether a cover glass belongs to it. The display distances here are the calculated paraxial image
  distances in air; only there is the picture sharp.
- Misprint corrected: A6 of surface 8 is printed as -2.42E-06, 2.42E-06 is meant. Only then is the
  picture sharp on the axis at all three positions.
- Misprint corrected: A12 of surface 1 is printed as 1.97E-14, -1.97E-14 is meant. Example 2 has
  -2.02E-14 there, and only then is the picture sharp away from the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
