# Zoom lens, 14 elements, 21.585 to 32.85 mm, f/4.5 to 5.65

- lens: US5170292A/embodiment-4
- source: US5170292A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.585 to 32.85
- f_number: 4.5 to 5.65
- half_field_deg: 44 to 33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 14
elements and 2 aspheric surfaces. The focal length is 21.585 to 32.85 mm at f/4.5 to 5.65, with a
half field of 44 to 33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d23 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 21.585 | 4.5 | 44 | 3.651 | 5.603 | 5.82 | 5.10378 |
| 2 | 26.6 | not given | not given | 11.131 | 6.151 | 2.538 | 10.678291 |
| 3 | 32.85 | 5.65 | 33 | 20.671 | 6.609 | 0.1 | 16.25141 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -339.7273 | 1.4 | 1.85026 / 32.28 | element 1 |
| 2 | 34.8367 | 6.7792 | air |  |
| 3 | 83.7098 | 4.025 | 1.603 / 65.48 | element 2 |
| 4 | 327.4126 | 0.1 | air |  |
| 5 | 39.1459 | 9.3653 | 1.57444 / 56.47 | element 3 |
| 6 | -79.0262 | d6 | air |  |
| 7 | 22.6291 | 1.4 | 1.757 / 47.87 | element 4 |
| 8 | 9.951 | 1.0019 | air |  |
| 9 | 17.5753 | 2.5 | 1.80518 / 25.43 | element 5 |
| 10 | 65.8266 | 1.644 | air |  |
| 11 | -26.4053 | 1.7 | 1.6968 / 56.49 | element 6 |
| 12 | -26.1199 | 1.1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -46.674 | 2.18 | 1.603 / 65.48 | element 7 |
| 15 | -20.1338 | 0.85 | air |  |
| 16 | -27.5313 | 2.25 | 1.48749 / 70.2 | element 8, asphere |
| 17 | -13.5722 | 0.2 | air |  |
| 18 | -161.1158 | 3.05 | 1.734 / 51.49 | element 9 |
| 19 | -17.7338 | 0.883 | air |  |
| 20 | -13.4699 | 1.25 | 1.69895 / 30.12 | element 10 |
| 21 | 32.3737 | 0.354 | air |  |
| 22 | 35.1267 | 5.05 | 1.603 / 65.48 | element 11 |
| 23 | -19.685 | d23 | air |  |
| 24 | -71.1125 | 3.55 | 1.84666 / 23.78 | element 12 |
| 25 | -22.7892 | 0.15 | air |  |
| 26 | -25.2759 | 1.14 | 1.84666 / 23.88 | element 13 |
| 27 | -44.0253 | 4.3383 | air |  |
| 28 | -15.2523 | 1.1 | 1.83481 / 42.72 | element 14, asphere |
| 29 | 2407.1072 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -4.1714E-06 | 4.2167E-08 | 9.213E-10 | 1.7517E-11 |
| 28 | 0 | 2.5829E-05 | 1.2129E-07 | -3.3129E-10 | 2.4481E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.585 | mm | 0.0863 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 26.6 | mm | 0.106 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 32.85 | mm | 0.131 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 26.8009). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 21 is printed as -32.3737 and taken as 32.3737. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
