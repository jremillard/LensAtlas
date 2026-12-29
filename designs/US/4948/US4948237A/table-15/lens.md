# Projection television lens of four groups with a cooled tube, 88.18 mm F/1, example 15

- lens: US4948237A/table-15
- source: US4948237A
- example: Example 15, Table 15, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 88.18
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

- Object at a distance of 692.35 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 36 degrees.
- Image: surface 10, asphere with the radius -341.28 and the terms in the table.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.857 | 9 | 1.49345 | asphere |
| 2 | 134.27 | 39 | air | asphere |
| 3 | 76.78 | 21 | 1.59149 |  |
| 4 | -309.25 | 21.5 | air |  |
| 5 | 578.96 | 8 | 1.49345 | asphere |
| 6 | -148.62 | 33.927 | air | asphere |
| 7 | -50.924 | 3.4048 | 1.49345 | asphere |
| 8 | -50.774 | 12 | 1.44473 | cooling liquid |
| 9 | infinity | 13.4 | 1.53994 | front glass of the tube |
| 10 | -341.28 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.1641588 | 1.4528285E-07 | -3.1447001E-10 | 5.4649631E-14 | 5.8785782E-19 |
| 2 | 4.3103714 | 8.7222134E-08 | -2.4314661E-10 | 3.7769396E-14 | 3.1237086E-18 |
| 5 | -1010.1001 | -1.6159663E-07 | 1.0714248E-10 | 6.3998611E-14 | -9.2463864E-17 |
| 6 | 9.7373972 | 4.322938E-07 | 4.1975823E-10 | 1.9688141E-13 | -1.1393583E-16 |
| 7 | 0.39626831 | -7.2942424E-07 | 1.0023198E-09 | -3.4842929E-13 | 9.8013676E-17 |
| 10 | 4.5813494 | -2.3355796E-07 | 1.18242E-10 | -1.4486896E-14 | 5.5873481E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_picture | focal length with the curved picture surface counted as the last refracting surface, air behind it |  | 88.18 | mm | 0.353 | printed | TABLE 18: f0/f2 times the focal length of surfaces 3 and 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts radii the other way round: positive if the center lies on the side of the
  screen. All radii and the terms of the aspheres have the other sign here.
- Object: the screen. The patent enlarges 5.4 inches on the tube to 45 inches on the screen, 8.4
  times. Here the light comes from the screen.
- Asphere of surface 1: A10 is printed with the other sign than in examples 1, 14 and 16, which have
  the same first lens. Their sign is right. The sag that the patent prints for this surface in TABLE
  19 or 20 proves it.
- Distance 6: the patent prints 31.450 in the tables 14, 15 and 16, but 1.578 for d6/d4 in TABLE 18.
  With 33.927 = 1.578 × 21.5 all power ratios of TABLE 18 follow to four digits, and the picture is
  sharp.
- Focal length: the printed value counts the curved picture surface (surface 10) as a refracting
  surface with air behind it, which follows from the table. The light never leaves the glass there.
  The lens as it is used has a focal length of 86.56 mm.
- Magnification: 0.1421 follows from the table for the middle of the picture. The printed 8.4
  (0.119) is for the whole picture with its distortion, so it is not compared.
- F-number: the patent says "not larger than 1" for all examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
