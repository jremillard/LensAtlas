# Projection lens for a television tube, 82.08 mm

- lens: US5200814A/table-7a
- source: US5200814A
- example: Table 7(A), in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.08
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
| 1 | 92.496 | 8.2061 | 1.58890 / 30.3 | asphere |
| 2 | 140.26 | 12.697 | air | asphere |
| 3 | -407.37 | 11.749 | 1.49334 / 57.9 | asphere |
| 4 | -322.9 | 0.5 | air | asphere |
| 5 | 95.176 | 21.675 | 1.62280 / 60.3 |  |
| 6 | -172.61 | 21.843 | air |  |
| 7 | 1127.8 | 7.2957 | 1.49334 / 57.9 | asphere |
| 8 | -151.78 | 27.984 | air | asphere |
| 9 | -51.543 | 3.3421 | 1.49334 / 57.9 | asphere |
| 10 | -50.132 | 12 | 1.44464 | cooling liquid |
| 11 | infinity | 13.4 | 1.53983 | front plate of the tube |
| 12 | -341.28 | 0 | air | asphere |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.252677 | 8.9568914E-07 | -2.1814219E-09 | 7.789129E-13 | -9.2050459E-17 |
| 2 | 5.9230633 | -7.8229976E-07 | -8.013934E-10 | 5.5336996E-13 | -1.288945E-16 |
| 3 | -18.355804 | 7.0309511E-07 | 4.1546167E-10 | 2.8583947E-14 | -1.0394242E-16 |
| 4 | -17.095596 | 2.6480564E-07 | -3.5712502E-11 | 6.2280096E-14 | -5.2936423E-17 |
| 7 | 768.32666 | -1.7966119E-07 | 3.8129366E-10 | 9.3625872E-15 | 1.6871918E-16 |
| 8 | -21.525909 | -3.2374192E-07 | 7.2176332E-10 | -1.1933054E-13 | 2.5380283E-16 |
| 9 | 0.53007919 | -3.4957948E-06 | 3.5448675E-09 | -2.3173867E-12 | 7.137737E-16 |
| 12 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.08 | mm | 0.33 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns with index and Abbe number are pictures in the text file. They were read from the page
  of the PDF; the calculated focal length confirms them.
- The patent speaks of a magnification of 9.3 on the screen; the table gives 8.69. It prints no
  F-number for this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
