# Projection television lens of four groups with a cooled tube, 89.84 mm F/1, example 11

- lens: US4948237A/table-11
- source: US4948237A
- example: Example 11, Table 11, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.84
- f_number: 1.0
- half_field_deg: 36.0
- wavelength_um: 0.5876
- reading: AI

## Description

A very bright and wide lens that throws the picture of a 5.4 inch cathode ray tube on a 45 inch
screen, by Hitachi. One glass lens does most of the work and three plastic aspheres correct it. The
last one touches the liquid that cools the tube, so there are fewer reflections and more contrast.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say for which wavelength the index in the material column is. It is about 545
  nm, green.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- CC of the patent is K, AE is A4, AF is A6, AG is A8 and AH is A10.

## System

- Object at a distance of 778.5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 36 degrees.
- Image: surface 10, sphere with the radius -450.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.123 | 9 | 1.49345 | asphere |
| 2 | 139.95 | 39 | air | asphere |
| 3 | 82.286 | 21 | 1.59149 |  |
| 4 | -211.45 | 21.5 | air |  |
| 5 | 591.88 | 8 | 1.49345 | asphere |
| 6 | -184.34 | 32.546 | air | asphere |
| 7 | -46.165 | 3.4048 | 1.49345 | asphere |
| 8 | -50.774 | 12 | 1.44473 | cooling liquid |
| 9 | infinity | 13.4 | 1.53994 | front glass of the tube |
| 10 | -450 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.11014238 | 4.0557516E-08 | -3.8034156E-10 | 1.0467207E-13 | -1.0216441E-17 |
| 2 | -1.1258515 | 3.3662629E-07 | -6.8052741E-11 | 7.8594474E-15 | 1.4127887E-17 |
| 5 | 73.586591 | 4.1347599E-07 | 9.0530258E-10 | 1.6080478E-13 | -9.5449617E-17 |
| 6 | 15.284604 | 1.137884E-06 | 1.416599E-09 | 5.8989424E-14 | -5.7270477E-18 |
| 7 | 0.03282035 | -2.8349061E-07 | 9.4406705E-10 | -3.9929326E-13 | 9.8059282E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 89.84 | mm | 0.359 | printed | TABLE 18: f0/f2 times the focal length of surfaces 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts radii the other way round: positive if the center lies on the side of the
  screen. All radii and the terms of the aspheres have the other sign here.
- Object: the screen. The patent enlarges 5.4 inches on the tube to 45 inches on the screen, 8.4
  times. Here the light comes from the screen.
- Radius 5: printed as -59188 without the decimal point. -591.88 fits the sag in TABLE 20.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 88.76 mm.
- Magnification: 0.1297 follows from the table for the middle of the picture. The printed 8.4
  (0.119) is for the whole picture with its distortion, so it is not compared.
- F-number: the patent says "not larger than 1" for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
