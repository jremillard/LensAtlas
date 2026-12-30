# Projection television lens of four groups with a cooled tube, 89.21 mm F/1, example 4

- lens: US4948237A/table-4
- source: US4948237A
- example: Example 4, Table 4, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 89.21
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
| 1 | 93.458 | 9 | 1.49345 | asphere |
| 2 | 128.99 | 43.281 | air | asphere |
| 3 | 73.559 | 21 | 1.59149 |  |
| 4 | -368.85 | 21.5 | air |  |
| 5 | 273.39 | 8 | 1.49345 | asphere |
| 6 | -194.98 | 32.546 | air | asphere |
| 7 | -48.557 | 3.4048 | 1.49345 | asphere |
| 8 | -50.774 | 12 | 1.44473 | cooling liquid |
| 9 | infinity | 13.4 | 1.53994 | front glass of the tube |
| 10 | -341.28 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.2664192 | 1.7901234E-07 | -2.6648247E-10 | 5.3309023E-14 | -8.0239526E-19 |
| 2 | 3.8892445 | 1.0617908E-07 | -2.3244952E-10 | 5.0928712E-14 | -4.8259182E-19 |
| 5 | 3.7900217 | -7.864164E-08 | 6.3702982E-11 | 1.9121684E-13 | -1.2365534E-16 |
| 6 | 12.871346 | 8.244535E-07 | 7.3619592E-11 | 4.3373835E-13 | -1.7469113E-16 |
| 7 | 0.22549291 | -2.9588538E-07 | 1.1933088E-09 | -6.2331525E-13 | 1.8522849E-16 |
| 10 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 89.21 | mm | 0.357 | printed | TABLE 18: f0/f2 times the focal length of surfaces 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts radii the other way round: positive if the center lies on the side of the
  screen. All radii and the terms of the aspheres have the other sign here.
- Object: the screen. The patent enlarges 5.4 inches on the tube to 45 inches on the screen, 8.4
  times. Here the light comes from the screen.
- Asphere of surface 6: A10 is printed with 10^-18. 10^-16 is right. The sag that the patent prints
  for this surface in TABLE 19 or 20 proves it.
- Asphere of surface 5: the conic constant is printed as -3.7900217. The plus sign is right. The sag
  that the patent prints for this surface in TABLE 19 or 20 proves it.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 87.81 mm.
- Magnification: 0.1262 follows from the table for the middle of the picture. The printed 8.4
  (0.119) is for the whole picture with its distortion, so it is not compared.
- F-number: the patent says "not larger than 1" for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
