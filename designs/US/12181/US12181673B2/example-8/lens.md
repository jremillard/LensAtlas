# Headset display optics with a saddle-shaped middle lens, 8 lenses, 40 deg

- lens: US12181673B2/example-8
- source: US12181673B2
- example: eighth example, tables 33 to 38
- type: headset eyepiece
- elements: 8
- surfaces: sphere, even asphere, anamorphic asphere
- materials: index and Abbe number, names of glass and plastics in the patent
- configurations: 1
- object: finite
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

Optics that send the picture of a tiny display (4.992 mm by 3.12 mm) through the light guide of
smart glasses into the eye. By Ricoh, from the patent "Propagation optical system and virtual image
display device". Five lenses form a picture inside the instrument, about twice as large. Near this
picture stands a middle lens that is not round: its first surface bends the light in x and spreads
it in y. So the light of the wide direction gets into the narrow end of the light guide. Two more
lenses show the picture to the eye at a distance of 1 m.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Where a surface has two radii, y: is the one in the y-z plane and x: the one in the x-z plane. x
  is the long, horizontal direction of the display.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵, with cx and cy one over the radii. The patent calls them AR_4, AR_6, AR_8, AR_10
  and AP_4 to AP_10. This is formula (B) of the patent.
- The surface numbers are those of the patent. Index and Abbe number are at the d line.

## System

- Object: the display. It touches surface 1 (distance 0). It measures 4.992 in x and 3.12 in y.
- Stop: surface 9. The patent gives no diameter.
- Aperture: not given.
- Fields, object height in mm as (x, y): (0, 0), (0, 1.56), (2.496, 0), (2.496, 1.56).
- Wavelengths: 0.5876 um. The main one is 0.5876 um. The patent names no other.
- Image: a virtual picture at a distance of 1 m, seen from behind surface 21. The eye is 15 mm
  behind surface 21 in examples 1 to 4. For this one the patent does not repeat it.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.70 | 1.51633 / 64.14 | cover glass of the display |
| 2 | sphere | infinity | 11.68 | air |  |
| 3 | even asphere | -36.658 | 2.29 | 1.53100 / 56 |  |
| 4 | even asphere | -6.405 | 0.61 | air |  |
| 5 | even asphere | 314.048 | 0.90 | 1.63200 / 23 |  |
| 6 | even asphere | 8.461 | 0.49 | air |  |
| 7 | even asphere | 6.118 | 2.18 | 1.53100 / 56 |  |
| 8 | even asphere | -98.683 | 0.20 | air |  |
| 9 | sphere | infinity | 19.56 | air | stop |
| 10 | even asphere | 101.987 | 3.03 | 1.53100 / 56 |  |
| 11 | even asphere | -6.326 | 4.34 | air |  |
| 12 | even asphere | -5.422 | 0.90 | 1.53100 / 56 |  |
| 13 | even asphere | 12.890 | 7.11 | air |  |
| 14 | anamorphic asphere | y: -21.507, x: 8.000 | 6.00 | 1.53100 / 56 | special surface of the middle lens |
| 15 | even asphere | -22.644 | 4.58 | air |  |
| 16 | even asphere | -150.920 | 6.00 | 1.63200 / 23 |  |
| 17 | even asphere | 21.927 | 1.19 | air |  |
| 18 | even asphere | 38.382 | 6.32 | 1.53100 / 56 |  |
| 19 | even asphere | -9.162 | 1.30 | air |  |
| 20 | sphere | infinity | 42.69 | 1.53100 / 56 | light guide, unfolded to a plate |
| 21 | sphere | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.11269E-04 | -4.14558E-05 | 8.67283E-06 | -6.72406E-07 |
| 4 | 0 | -9.13789E-04 | 2.62842E-04 | -1.87087E-05 | 2.71956E-07 |
| 5 | 0 | -1.74793E-03 | 4.15319E-04 | -3.83713E-05 | 8.66332E-07 |
| 6 | 0 | -2.41644E-04 | 3.47680E-05 | -3.20938E-07 | -2.85222E-07 |
| 7 | 0 | -7.19498E-04 | -1.69695E-04 | 1.65791E-05 | -3.93746E-07 |
| 8 | 0 | -7.12040E-04 | -2.80635E-05 | 5.67887E-07 | 2.26008E-07 |
| 10 | 0 | -4.58508E-05 | 1.81668E-05 | -3.64516E-07 | 3.16062E-09 |
| 11 | 0 | 1.57308E-03 | 7.36628E-06 | -2.46278E-07 | 1.08623E-08 |
| 12 | 0 | 1.49467E-03 | -8.47791E-05 | -2.29808E-07 | 8.47463E-08 |
| 13 | 0 | -3.23060E-03 | 3.06788E-05 | -2.06797E-07 | 4.04231E-09 |
| 15 | 0 | -7.31884E-05 | 1.03905E-05 | -2.12958E-07 | 1.38466E-09 |
| 16 | 0 | -4.78743E-04 | -4.60809E-06 | 5.68828E-08 | -7.11595E-09 |
| 17 | 0 | -2.31219E-04 | 6.13585E-06 | -1.40930E-07 | 6.83235E-10 |
| 18 | 0 | -5.60999E-05 | 6.80013E-06 | -1.16103E-07 | 6.50097E-10 |
| 19 | -0.575 | -3.35421E-05 | 6.88178E-07 | -3.79580E-09 | 2.43121E-10 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 0 | 0 | 2.58245E-04 | -9.32734E-06 | 1.54793E-07 | -9.75409E-10 | -1.25053E+00 | -1.16556E+00 | -9.79655E-01 | -8.91028E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ang_y | full vertical angle of view, twice the angle of the middle ray behind surface 21 | (0, 1.56) | 18.9 | deg | 0.3 | printed | text, angle of view |
| ang_x | full horizontal angle of view, twice the angle of the middle ray behind surface 21 | (2.496, 0) | 35.3 | deg | 0.3 | printed | text, angle of view |
| ang_d | full diagonal angle of view, twice the angle of the middle ray behind surface 21 | (2.496, 1.56) | 40.0 | deg | 0.3 | printed | text, angle of view |
| mag_relay | magnification of surfaces 1 to 13, paraxial | object at the display | 1.92 |  | 0.015 | printed | table 38 |
| ratio_a | distance from surface 8 to 10 over the distance from surface 3 to 13 |  | 0.57 |  | 0.011 | printed | table 38 |
| ratio_b | distance from surface 14 to 19 over the distance from surface 3 to 19 |  | 0.37 |  | 0.011 | printed | table 38 |
| ratio_c | distance from surface 16 to 19 over the distance from surface 3 to 13 |  | 0.39 |  | 0.011 | printed | table 38 |
| pos_1 | place of the inner picture, measured from surface 14, over the diagonal 5.89 | paraxial, in air | -0.21 |  | 0.011 | printed | table 38 |

## Printed but not compared

- The ratios with Rp, Rn and Sag: they describe only the shape of surface 14.
- Lateral aberrations: only as curves in figures. They were calculated with an ideal lens of 17 mm
  focal length behind the light guide.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The angles come out as 19.03, 35.34 and 40.20 deg. Behind surface 21 the rays of one
  display point, in a beam about 0.6 to 0.8 mm wide, fan out from their best common point by less
  than 0.3 arc minutes (rms).
- `mag_relay` is printed without the minus sign. The inner picture is upside down, so the
  magnification is negative.
- Table 36 heads the second column "AR_5". It must be AR_6.
- The virtual distance is very sensitive to rounding. The paraxial rays seem to come from 2.1 m in y
  and 38.5 m in x. The patent says 1 m, for the whole picture.
- `pos_1` is negative because the inner picture lies in front of surface 14. The text for examples 6
  to 9 (paragraph 239) says so too. An earlier place (paragraph 79) describes the sign the other way
  round.
- The real light guide folds the light many times and is unrolled here into one plate.
- The text (paragraph 266) calls the rear of the middle lens flat. The table prints an aspheric
  surface 15 with a radius of -22.644 mm, and that is used here.
