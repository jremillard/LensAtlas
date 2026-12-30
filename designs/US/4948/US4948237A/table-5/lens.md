# Projection television lens of four groups with a cooled tube, 87.87 mm F/1, example 5

- lens: US4948237A/table-5
- source: US4948237A
- example: Example 5, Table 5, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 87.87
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
| 1 | 87.423 | 9 | 1.49345 | asphere |
| 2 | 116.16 | 39 | air | asphere |
| 3 | 74.958 | 21 | 1.59149 |  |
| 4 | -319.83 | 21.5 | air |  |
| 5 | 370.67 | 8 | 1.49345 | asphere |
| 6 | -155.95 | 32.546 | air | asphere |
| 7 | -47.564 | 3.4048 | 1.49345 | asphere |
| 8 | -50.774 | 12 | 1.44473 | cooling liquid |
| 9 | infinity | 13.4 | 1.53994 | front glass of the tube |
| 10 | -450 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.4067421 | 6.4013875E-08 | -3.0181679E-10 | 5.58080991E-14 | 1.289793E-18 |
| 2 | 3.2197342 | -5.4086545E-08 | -2.6845326E-10 | 5.4731166E-14 | -1.2709377E-18 |
| 5 | -8.0400534 | -9.2659548E-08 | 9.8153402E-11 | 3.2796243E-13 | -1.1768708E-16 |
| 6 | 11.336041 | 9.5627183E-07 | 1.5141205E-10 | 5.3930677E-13 | -1.1389819E-16 |
| 7 | 0.19618767 | -7.1182228E-07 | 1.5682604E-09 | -7.872489E-13 | 2.177088E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 87.87 | mm | 0.351 | printed | TABLE 18: f0/f2 times the focal length of surfaces 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts radii the other way round: positive if the center lies on the side of the
  screen. All radii and the terms of the aspheres have the other sign here.
- Object: the screen. The patent enlarges 5.4 inches on the tube to 45 inches on the screen, 8.4
  times. Here the light comes from the screen.
- Asphere of surface 5: A6 is printed with 10^-10. 10^-11 is right. The sag that the patent prints
  for this surface in TABLE 19 or 20 proves it.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 86.82 mm.
- Magnification: 0.1252 follows from the table for the middle of the picture. The printed 8.4
  (0.119) is for the whole picture with its distortion, so it is not compared.
- F-number: the patent says "not larger than 1" for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
