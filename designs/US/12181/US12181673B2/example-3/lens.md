# Headset display optics with a cylinder-like middle lens, 8 lenses, 40 deg

- lens: US12181673B2/example-3
- source: US12181673B2
- example: third example, tables 9 to 12
- type: headset eyepiece
- elements: 8
- surfaces: sphere, even asphere, toroid with asphere
- materials: index and Abbe number, names of glass and plastics in the patent
- configurations: 1
- object: finite
- half_field_deg: 20.05
- wavelength_um: 0.5876
- reading: AI

## Description

Optics that send the picture of a tiny display (4.992 mm by 3.12 mm) through the light guide of
smart glasses into the eye. By Ricoh, from the patent "Propagation optical system and virtual image
display device". Five lenses form a picture inside the instrument, about twice as large. Near this
picture stands a middle lens that is not round: its first surface is a cylinder with an aspheric
curve, which bends the light in x only. So the light of the wide direction gets into the narrow end
of the light guide. Two more lenses show the picture to the eye at a distance of 1 m.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Where a surface has two radii, y: is the one in the y-z plane and x: the one in the x-z plane. x
  is the long, horizontal direction of the display.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Toroid with asphere, surface 14: a curve z(x) of the same formula, with x in place of r and with
  the radius in x, is moved along y. The radius in y is infinite, so the surface is a cylinder with
  an aspheric curve.
- The surface numbers are those of the patent. Index and Abbe number are at the d line.

## System

- Object: the display. It touches surface 1 (distance 0). It measures 4.992 in x and 3.12 in y.
- Stop: surface 9. The patent gives no diameter.
- Aperture: not given.
- Fields, object height in mm as (x, y): (0, 0), (0, 1.56), (2.496, 0), (2.496, 1.56).
- Wavelengths: 0.5876 um. The main one is 0.5876 um. The patent names no other.
- Image: a virtual picture at a distance of 1 m, seen from behind surface 21. The eye is 15 mm
  behind surface 21.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.70 | 1.51633 / 64.14 | cover glass of the display |
| 2 | sphere | infinity | 11.79 | air |  |
| 3 | sphere | 1095.716 | 2.62 | 1.53100 / 56 |  |
| 4 | even asphere | -6.060 | 0.20 | air |  |
| 5 | even asphere | -14.288 | 0.90 | 1.63200 / 23 |  |
| 6 | sphere | 25.047 | 0.20 | air |  |
| 7 | even asphere | 10.859 | 1.85 | 1.53100 / 56 |  |
| 8 | even asphere | -21.467 | 0.20 | air |  |
| 9 | sphere | infinity | 18.01 | air | stop |
| 10 | sphere | -2890.588 | 4.00 | 1.53100 / 56 |  |
| 11 | even asphere | -6.424 | 4.79 | air |  |
| 12 | even asphere | -5.714 | 1.30 | 1.53100 / 56 |  |
| 13 | even asphere | 11.091 | 6.98 | air |  |
| 14 | toroid with asphere | y: infinity, x: 6.526 | 6.00 | 1.53100 / 56 | special surface of the middle lens |
| 15 | sphere | infinity | 4.39 | air |  |
| 16 | even asphere | -46.560 | 4.81 | 1.63200 / 23 |  |
| 17 | even asphere | 26.657 | 0.74 | air |  |
| 18 | even asphere | 39.028 | 7.96 | 1.53100 / 56 |  |
| 19 | even asphere | -9.147 | 1.30 | air |  |
| 20 | sphere | infinity | 42.69 | 1.53100 / 56 | light guide, unfolded to a plate |
| 21 | sphere | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 8.51017E-05 | 6.09650E-06 | -1.57281E-06 | 1.13219E-07 |
| 5 | 0 | 6.11496E-05 | -8.52846E-05 | -3.56573E-06 | 2.15850E-07 |
| 7 | 0 | -2.40046E-03 | 8.91528E-06 | 6.53305E-06 | -5.24843E-07 |
| 8 | -70.000 | -2.69923E-03 | -1.23764E-05 | 2.41996E-06 | -2.45192E-07 |
| 11 | 0 | 1.64239E-03 | -1.31771E-05 | 3.60878E-07 | 6.00088E-09 |
| 12 | 0 | 5.09632E-04 | -3.72173E-05 | 1.40317E-06 | 3.22115E-08 |
| 13 | 0 | -4.62292E-03 | 1.26195E-04 | -2.85056E-06 | 3.65411E-08 |
| 14 | 0 | 4.24759E-03 | -3.70432E-04 | 1.15043E-05 | -1.35451E-07 |
| 16 | 0 | 1.08929E-04 | -3.60636E-05 | 1.21625E-06 | -2.89565E-08 |
| 17 | 0 | 6.69376E-05 | -2.29243E-06 | -2.89254E-08 | 1.08118E-10 |
| 18 | 0 | -1.03824E-05 | 4.93013E-06 | -9.17496E-08 | 5.12229E-10 |
| 19 | -0.430 | -3.98452E-05 | 5.86308E-07 | -1.41830E-08 | 3.08098E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ang_y | full vertical angle of view, twice the angle of the middle ray behind surface 21 | (0, 1.56) | 18.1 | deg | 0.3 | printed | text, angle of view |
| ang_x | full horizontal angle of view, twice the angle of the middle ray behind surface 21 | (2.496, 0) | 35.9 | deg | 0.3 | printed | text, angle of view |
| ang_d | full diagonal angle of view, twice the angle of the middle ray behind surface 21 | (2.496, 1.56) | 40.1 | deg | 0.3 | printed | text, angle of view |
| mag_relay | magnification of surfaces 1 to 13, paraxial | object at the display | -1.92 |  | 0.015 | printed | table 12 |
| ratio_a | distance from surface 8 to 10 over the distance from surface 3 to 13 |  | 0.53 |  | 0.011 | printed | table 12 |
| ratio_b | distance from surface 14 to 19 over the distance from surface 3 to 19 |  | 0.37 |  | 0.011 | printed | table 12 |
| ratio_c | distance from surface 16 to 19 over the distance from surface 3 to 13 |  | 0.40 |  | 0.011 | printed | table 12 |
| pos_1 | place of the inner picture, measured from surface 14, over the diagonal 5.89 | paraxial, in air | -0.29 |  | 0.011 | printed | table 12 |
| ratio_f | focal length of surfaces 3 to 13 over that of surfaces 3 to 8 | paraxial | 0.57 |  | 0.011 | printed | table 12 |

## Printed but not compared

- The ratio Sag/H of the special surface, 0.10 to 0.13: it depends on how the circle is fitted.
- Lateral aberrations: only as curves in figures. They were calculated with an ideal lens of 17 mm
  focal length behind the light guide.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The angles come out as 18.10, 35.88 and 40.11 deg. Behind surface 21 the rays of one
  display point, in a beam about 0.6 to 0.8 mm wide, fan out from their best common point by less
  than 0.7 arc minutes (rms).
- Table 10 prints A6 of surface 7 as "8.91528E-00". It is read as 8.91528E-06. With the printed
  value the rays from the sides of the display (x = 2.496) are lost.
- The virtual distance is very sensitive to rounding. The paraxial rays seem to come from 0.6 m in y
  and 0.9 m in x. The patent says 1 m, for the whole picture.
- `pos_1` is negative because the inner picture lies in front of surface 14. The text of the patent
  describes this sign the other way round, but the printed number fits only like this.
- The real light guide folds the light many times and is unrolled here into one plate.
