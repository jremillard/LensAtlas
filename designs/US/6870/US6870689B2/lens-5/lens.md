# Zoom projection lens, 10 elements, 26 to 32.5 mm

- lens: US6870689B2/lens-5
- source: US6870689B2
- example: Lens 5, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 26 to 32.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Nittoh Kogaku K.K. from the patent "Projection zoom lens system and
projector". It has 10 elements and 4 aspheric surfaces. The focal length is 26 to 32.5 mm. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d6 | d8 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 26 | not given | not given | 13.05 | 11.31 | 1 | 32.95 | 0.009314 |
| 2 | 29.26 | not given | not given | 11.68 | 7.35 | 4.01 | 35.27 | -0.002156 |
| 3 | 32.5 | not given | not given | 10.95 | 3.26 | 7.21 | 36.89 | -0.000118 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.483 | 2.67 | 1.78971 / 43.93 | element 1 |
| 2 | 105.966 | 0.2 | air |  |
| 3 | 71.917 | 1.8 | 1.73201 / 54.67 | element 2, asphere |
| 4 | 21.604 | 7.19 | air | asphere |
| 5 | 1354.856 | 1.2 | 1.61495 / 58.58 | element 3 |
| 6 | 29.31 | d6 | air |  |
| 7 | 65.153 | 3.61 | 1.83874 / 37.34 | element 4 |
| 8 | -519.371 | d8 | air |  |
| 9 | 37.524 | 5.59 | 1.81031 / 40.73 | element 5 |
| 10 | -149.833 | 9.1 | air |  |
| 11 | -32.108 | 1.2 | 1.76785 / 26.61 | element 6 |
| 12 | 33.36 | 6.22 | air |  |
| 13 | 79.398 | 5 | 1.77582 / 49.62 | element 7 |
| 14 | -28.776 | d14 | air |  |
| 15 | 29.911 | 4.28 | 1.74651 / 49.33 | element 8, asphere |
| 16 | 29590.411 | 0.54 | air | asphere |
| 17 | 316.781 | 1.2 | 1.70386 / 30.05 | element 9 |
| 18 | 22.003 | d18 | air |  |
| 19 | 32 | 14 | 1.51852 / 64.2 | element 10 |
| 20 | -110 | 4.88 | air |  |
| 21 | infinity | 3 | 1.48897 / 70.44 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.1882E-06 | -2.868E-08 | 4.9391E-11 | -2.5052E-14 |
| 4 | 0 | 5.2263E-06 | -2.7242E-08 | -4.8568E-11 | 1.4544E-13 |
| 15 | 0 | -5.9351E-06 | -6.2041E-08 | 1.0272E-10 | -4.0181E-12 |
| 16 | 0 | -2.1016E-06 | -4.0598E-08 | -4.0886E-10 | -1.4094E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | lens table of Lens 5 in text.md |
| f_2 | focal length | position 2 | 29.26 | mm | 0.117 | printed | lens table of Lens 5 in text.md |
| f_3 | focal length | position 3 | 32.5 | mm | 0.13 | printed | lens table of Lens 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the text says that the values are for a screen 2 m away. The image then lies at the last
  surface of the table, the end of the cover glass.
