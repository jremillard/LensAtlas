# Projection lens for a television tube, 86.24 mm, F/0.93

- lens: US5200814A/table-1a
- source: US5200814A
- example: Table 1(A), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 86.24
- f_number: 0.93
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

- Object at a distance of 787.6 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.999 | 8.874 | 1.49334 / 57.9 | asphere |
| 2 | 188.61 | 19 | air | asphere |
| 3 | -189.8 | 9.2 | 1.49334 / 57.9 | asphere |
| 4 | -160.57 | 0.8223 | air | asphere |
| 5 | 73.028 | 31 | 1.62280 / 60.03 |  |
| 6 | -100 | 2.4 | 1.79174 / 25.7 |  |
| 7 | -298.27 | 12.2 | air |  |
| 8 | 18188 | 9.1432 | 1.49334 / 57.9 | asphere |
| 9 | -198.57 | 30.906 | air | asphere |
| 10 | -52.6 | 3.4048 | 1.49334 / 57.9 | asphere |
| 11 | -50.774 | 12 | 1.44464 | cooling liquid |
| 12 | infinity | 13.4 | 1.53983 | front plate of the tube |
| 13 | -341.28 | 0 | air | asphere |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -22.091248 | 7.1452882E-07 | -1.625114E-09 | 4.8222738E-13 | -4.2599762E-17 |
| 2 | 2.1841469 | -1.3045701E-06 | 4.1991921E-10 | -1.8164626E-13 | 3.6866791E-17 |
| 3 | 11.628045 | 2.2424447E-06 | 7.12626E-10 | -2.9057843E-13 | 3.4258433E-17 |
| 4 | 7.8451805 | 1.8531955E-06 | 9.786584E-11 | -9.7439316E-15 | -7.0563651E-18 |
| 8 | 198426.56 | -9.8303516E-09 | -3.2923198E-10 | 2.0638499E-13 | -1.8752912E-17 |
| 9 | 10.558845 | 8.3145824E-07 | 3.0054714E-10 | -1.7884294E-13 | 1.7736483E-16 |
| 10 | -0.93910939 | -3.6342744E-06 | 1.6067425E-09 | -1.0267507E-12 | 1.7319606E-16 |
| 13 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.24 | mm | 0.34 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The columns with index and Abbe number are pictures in the text file. They were read from the page
  of the PDF; the calculated focal length confirms them.
- The patent speaks of a magnification of 8.4 on the screen; the table gives 8.15.
- The table holds up to about F/1.05 (a path difference of about 4 wavelengths on the axis). At the
  printed F/0.93 the outermost ray goes far astray, for a reason that is not known.
- The table was read by an AI from the text of the patent and traced before it was taken.
