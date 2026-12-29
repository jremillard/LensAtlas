# Projection television lens of four groups with a cooled tube, 90.09 mm F/1, example 9

- lens: US4948237A/table-9
- source: US4948237A
- example: Example 9, Table 9, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 90.09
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
- Image: surface 10, asphere with the radius -341.28 and the terms in the table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.86 | 9 | 1.49345 | asphere |
| 2 | 139.15 | 39 | air | asphere |
| 3 | 79.785 | 21 | 1.59149 |  |
| 4 | -244.27 | 24.654 | air |  |
| 5 | 223.6 | 8 | 1.49345 | asphere |
| 6 | -258.01 | 32.546 | air | asphere |
| 7 | -47.743 | 3.4048 | 1.49345 | asphere |
| 8 | -50.774 | 12 | 1.44473 | cooling liquid |
| 9 | infinity | 13.4 | 1.53994 | front glass of the tube |
| 10 | -341.28 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.022394071 | 4.3657103E-08 | -3.3891742E-10 | 1.0789441E-13 | -1.1142154E-17 |
| 2 | -1.087498 | 3.4564325E-07 | -6.23751E-11 | 2.1995476E-14 | 1.1536394E-17 |
| 5 | -0.1989429 | 5.6583524E-07 | 8.641425E-10 | 1.6061285E-13 | -2.5071735E-17 |
| 6 | 15.642459 | 9.5472787E-07 | 1.4385057E-09 | -7.3680939E-15 | 6.1848468E-17 |
| 7 | -0.069071711 | -5.7523983E-07 | 6.3746665E-10 | -1.2433776E-13 | -5.9225404E-17 |
| 10 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 90.09 | mm | 0.36 | printed | TABLE 18: f0/f2 times the focal length of surfaces 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts radii the other way round: positive if the center lies on the side of the
  screen. All radii and the terms of the aspheres have the other sign here.
- Object: the screen. The patent enlarges 5.4 inches on the tube to 45 inches on the screen, 8.4
  times. Here the light comes from the screen.
- Light on the axis: only the outermost ring of the aperture misses, the rest is sharp.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 88.71 mm.
- Magnification: 0.1286 follows from the table for the middle of the picture. The printed 8.4
  (0.119) is for the whole picture with its distortion, so it is not compared.
- F-number: the patent says "not larger than 1" for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
