# Projection television lens of four groups with a cooled tube, 89.19 mm F/1, example 17

- lens: US4948237A/table-17
- source: US4948237A
- example: Example 17, Table 17, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.19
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
| 1 | 90.591 | 9 | 1.49345 | asphere |
| 2 | 123.05 | 39 | air | asphere |
| 3 | 75.235 | 23 | 1.59149 |  |
| 4 | -317.11 | 21.5 | air |  |
| 5 | 413.78 | 8 | 1.49345 | asphere |
| 6 | -165.41 | 32.546 | air | asphere |
| 7 | -50.924 | 3.4048 | 1.49345 | asphere |
| 8 | -50.774 | 12 | 1.44473 | cooling liquid |
| 9 | infinity | 13.4 | 1.53994 | front glass of the tube |
| 10 | -341.28 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.2859335 | 7.5659557E-08 | -2.6409963E-10 | 5.2932237E-14 | -6.2323411E-19 |
| 2 | 3.4412994 | -1.0482367E-08 | -2.2305685E-10 | 4.9605316E-14 | -6.5963104E-20 |
| 5 | 17.817551 | -2.30127E-07 | 4.0447479E-11 | 2.5752534E-13 | -1.175621E-16 |
| 6 | 10.841446 | 7.6284545E-07 | 9.5223537E-11 | 4.8961611E-13 | -1.5507707E-16 |
| 7 | 0.3524362 | -6.3508338E-07 | 1.053146E-09 | -4.5824705E-13 | 1.3755452E-16 |
| 10 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 89.19 | mm | 0.357 | printed | TABLE 18: f0/f2 times the focal length of surfaces 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts radii the other way round: positive if the center lies on the side of the
  screen. All radii and the terms of the aspheres have the other sign here.
- Object: the screen. The patent enlarges 5.4 inches on the tube to 45 inches on the screen, 8.4
  times. Here the light comes from the screen.
- Asphere of surface 2: the power of ten of A8 is missing in the table. 10^-14 is taken, as in the
  other examples.
- Asphere of surface 7: the last digits of the power of ten of A8 are missing in the text. 10^-13 is
  taken: with it the light meets in one point, with 10^-12 or 10^-14 it does not.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 87.75 mm.
- Magnification: 0.1263 follows from the table for the middle of the picture. The printed 8.4
  (0.119) is for the whole picture with its distortion, so it is not compared.
- F-number: the patent says "not larger than 1" for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
