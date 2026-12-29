# Projection lens for a television tube, 135.2 mm, F/1.09

- lens: US5642229A/embodiment-9
- source: US5642229A
- example: Embodiment 9 (Tables 18 and 19), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.09
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Mitsubishi Electric, from the patent "Projection lens unit". It
throws the picture of a bright one-color tube on a large screen. It has six lenses, some of plastic
with aspheres and some of glass. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2879.142 from surface 1.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- F-number 1.09 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.137 | 11.977 | 1.5891 / 61.3 |  |
| 2 | 271.368 | 4.341 | air |  |
| 3 | 234.507 | 8.826 | 1.4920 / 55.4 | asphere |
| 4 | 190.735 | 49.225 | air | asphere |
| 5 | 131.617 | 26.2 | 1.5891 / 61.3 |  |
| 6 | -250.442 | 15 | air |  |
| 7 | -515.411 | 10.256 | 1.4920 / 55.4 | asphere |
| 8 | -353.257 | 35.638 | air | asphere |
| 9 | 182.555 | 9.988 | 1.4920 / 55.4 | asphere |
| 10 | 812.097 | 29.549 | air | asphere |
| 11 | -63.591 | 3 | 1.6200 / 36.3 |  |
| 12 | infinity | 11 | 1.3997 | cooling liquid |
| 13 | infinity | 11 | 1.5374 | glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -10.3063 | -1.017E-07 | 2.112E-11 | -1.939E-15 | 5.057E-20 |
| 4 | 4.0175 | -1.052E-07 | 4.329E-11 | -3.533E-15 | 4.099E-19 |
| 7 | 7.2167 | -2.099E-07 | 1.552E-11 | -1.124E-14 | 1.593E-18 |
| 8 | 26.5034 | -3.064E-07 | 1.732E-11 | 1.043E-16 | 1.015E-18 |
| 9 | -4.8797 | -7.497E-07 | -8.052E-11 | -1.312E-13 | 2.454E-17 |
| 10 | -30 | -5.194E-07 | -1.899E-10 | -8.096E-14 | 1.594E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 11 | mm | 1.5 | printed | last distance of the table |
| f0_over_f1 | focal length of the whole lens divided by that of the first lens | paraxial | 0.235 |  | 0.002 | printed | text |
| f2_over_f45 | focal length of the second lens divided by that of the fourth and fifth together | paraxial | -5.63 |  | 0.02 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: not printed. The table gives 135.2 mm.
- The paraxial image lies about 1 mm behind the end of the table, in all embodiments. The index is
  for yellow light, while the tubes are used with green light near 545 nm, which is focused earlier.
  The tolerance allows for that.
- F-number: the text gives 1.09 for the embodiments 7 to 11.
- The table was read by an AI from the text of the patent and traced before it was taken.
