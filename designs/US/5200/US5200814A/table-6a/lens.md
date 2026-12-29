# Projection lens for a television tube, 84.2 mm

- lens: US5200814A/table-6a
- source: US5200814A
- example: Table 6(A), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.2
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a television set with projection from behind, by Hitachi. It throws the picture of a
bright one-color tube on a screen of 45 or 50 inches, less than 80 cm away. Weak aspheric plastic
lenses surround one strong glass lens; in some versions the glass lens is a cemented pair, for the
green tube, whose light has several colors. Cooling liquid fills the space between the last lens and
the tube, whose inner face is aspheric too. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the green light of the tube. The Abbe numbers are
  those of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 790 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 78 mm
  for drawings.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.371 | 8.874 | 1.58890 / 30.3 | asphere |
| 2 | 135.02 | 18.997 | air | asphere |
| 3 | -271.78 | 9.5 | 1.49334 / 57.9 | asphere |
| 4 | -176.11 | 0.5 | air | asphere |
| 5 | 73.877 | 30 | 1.62280 / 60.3 |  |
| 6 | -78 | 2.5 | 1.79174 / 25.7 |  |
| 7 | -205.9 | 13.3 | air |  |
| 8 | 516.05 | 7.2957 | 1.49334 / 57.9 | asphere |
| 9 | -294.53 | 30.113 | air | asphere |
| 10 | -51.543 | 3.3421 | 1.49334 / 57.9 | asphere |
| 11 | -50.132 | 12 | 1.44464 | cooling liquid |
| 12 | infinity | 13.4 | 1.53983 | front plate of the tube |
| 13 | -341.28 | 0 | air | asphere |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -17.822083 | 9.6200438E-07 | -2.2860192E-09 | 7.5216228E-13 | -7.5183611E-17 |
| 2 | 4.3537569 | -8.8163574E-07 | -9.8732666E-10 | 3.8056613E-13 | -4.1792963E-17 |
| 3 | -56.912933 | 1.4778507E-06 | 2.1591005E-10 | -4.7389959E-14 | -1.5920805E-17 |
| 4 | -23.624878 | 8.2483166E-07 | -4.2019499E-11 | 1.1675746E-13 | -4.8150963E-17 |
| 8 | 157.41711 | 4.0271578E-07 | 1.319058E-11 | -1.4982471E-13 | 4.1693026E-17 |
| 9 | -27.295013 | 9.4030571E-07 | 4.5176818E-10 | -3.5836557E-13 | 1.5429416E-16 |
| 10 | 0.53007919 | -3.4957948E-06 | 3.5448675E-09 | -2.3173867E-12 | 7.137737E-16 |
| 13 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.2 | mm | 0.34 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns with index and Abbe number are pictures in the text file. They were read from the page
  of the PDF; the calculated focal length confirms them.
- The patent speaks of a magnification of 9.3 on the screen; the table gives 8.43. It prints no
  F-number for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
