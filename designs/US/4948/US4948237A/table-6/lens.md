# Projection television lens of four groups with a cooled tube, 90.15 mm F/1, example 6

- lens: US4948237A/table-6
- source: US4948237A
- example: Example 6, Table 6, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.15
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
| 1 | 104.23 | 9 | 1.49345 | asphere |
| 2 | 117.96 | 42.534 | air | asphere |
| 3 | 78.6 | 21 | 1.59149 |  |
| 4 | -285.61 | 25.016 | air |  |
| 5 | 250.2 | 8 | 1.49345 | asphere |
| 6 | -179.58 | 36.689 | air | asphere |
| 7 | -46.965 | 3.4048 | 1.49345 | asphere |
| 8 | -50.774 | 12 | 1.44473 | cooling liquid |
| 9 | infinity | 13.4 | 1.53994 | front glass of the tube |
| 10 | -450 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.3965778 | 8.9570563E-08 | -1.807392E-10 | 5.2529358E-14 | -4.3264499E-18 |
| 2 | 3.0749426 | 2.0190362E-07 | -2.1876505E-10 | 7.9875288E-14 | -5.1476335E-18 |
| 5 | 21.336594 | 3.3383841E-08 | 1.5271083E-10 | 2.069865E-13 | -1.6262894E-16 |
| 6 | 15.076676 | 1.0398735E-06 | 3.1027447E-10 | 4.1466656E-13 | -1.7967539E-16 |
| 7 | -0.10662705 | -8.9678522E-09 | 5.6648997E-10 | -2.1703478E-13 | 1.5358719E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 90.15 | mm | 0.361 | printed | TABLE 18: f0/f2 times the focal length of surfaces 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts radii the other way round: positive if the center lies on the side of the
  screen. All radii and the terms of the aspheres have the other sign here.
- Object: the screen. The patent enlarges 5.4 inches on the tube to 45 inches on the screen, 8.4
  times. Here the light comes from the screen.
- Asphere of surface 2: the power of ten of A8 is missing in the table. 10^-14 is taken, as in the
  other examples.
- Light on the axis: only the outermost ring of the aperture misses, the rest is sharp.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 89.01 mm.
- Magnification: 0.1283 follows from the table for the middle of the picture. The printed 8.4
  (0.119) is for the whole picture with its distortion, so it is not compared.
- F-number: the patent says "not larger than 1" for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
