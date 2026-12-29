# Headset display optics with a saddle-shaped middle lens, 8 lenses, 40 deg

- lens: US12181673B2/example-7
- source: US12181673B2
- example: seventh example, tables 27 to 32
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
| 2 | sphere | infinity | 11.73 | air |  |
| 3 | even asphere | -39.484 | 2.25 | 1.53100 / 56 |  |
| 4 | even asphere | -6.520 | 0.52 | air |  |
| 5 | even asphere | 249.561 | 0.90 | 1.63200 / 23 |  |
| 6 | even asphere | 8.470 | 0.47 | air |  |
| 7 | even asphere | 6.135 | 2.35 | 1.53100 / 56 |  |
| 8 | even asphere | -102.133 | 0.20 | air |  |
| 9 | sphere | infinity | 19.21 | air | stop |
| 10 | even asphere | 107.278 | 2.84 | 1.53100 / 56 |  |
| 11 | even asphere | -6.335 | 4.37 | air |  |
| 12 | even asphere | -5.458 | 0.91 | 1.53100 / 56 |  |
| 13 | even asphere | 12.997 | 7.62 | air |  |
| 14 | anamorphic asphere | y: -40.807, x: 6.898 | 6.00 | 1.53100 / 56 | special surface of the middle lens |
| 15 | even asphere | -55.552 | 4.45 | air |  |
| 16 | even asphere | -343.746 | 6.00 | 1.63200 / 23 |  |
| 17 | even asphere | 21.336 | 1.24 | air |  |
| 18 | even asphere | 37.567 | 6.38 | 1.53100 / 56 |  |
| 19 | even asphere | -9.081 | 1.30 | air |  |
| 20 | sphere | infinity | 42.69 | 1.53100 / 56 | light guide, unfolded to a plate |
| 21 | sphere | infinity |  | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.17712E-04 | -4.12854E-05 | 9.72053E-06 | -7.35922E-07 |
| 4 | 0 | -1.08045E-03 | 3.13349E-04 | -2.31998E-05 | 3.79760E-07 |
| 5 | 0 | -1.82779E-03 | 4.61859E-04 | -4.28284E-05 | 9.44787E-07 |
| 6 | 0 | -2.43031E-04 | 3.51200E-05 | -1.19390E-07 | -3.07823E-07 |
| 7 | 0 | -7.30612E-04 | -1.73556E-04 | 1.74989E-05 | -4.20640E-07 |
| 8 | 0 | -7.41881E-04 | -2.57386E-05 | 3.82801E-07 | 2.35566E-07 |
| 10 | 0 | -8.46081E-05 | 1.90782E-05 | -4.23332E-07 | 2.52192E-09 |
| 11 | 0 | 1.62297E-03 | 3.65626E-06 | -5.51422E-08 | 6.06075E-09 |
| 12 | 0 | 2.13648E-03 | -1.49079E-04 | 4.25285E-06 | -2.33543E-08 |
| 13 | 0 | -3.13931E-03 | 2.73068E-05 | 1.51446E-07 | -5.98917E-09 |
| 15 | 0 | -7.02120E-05 | 1.05079E-05 | -2.40669E-07 | 2.46177E-09 |
| 16 | 0 | -4.78743E-04 | -4.60809E-06 | 5.68828E-08 | -7.11595E-09 |
| 17 | 0 | -2.12149E-04 | 6.07956E-06 | -1.48577E-07 | 7.51206E-10 |
| 18 | 0 | -4.95982E-05 | 6.93974E-06 | -1.20040E-07 | 6.78296E-10 |
| 19 | -0.579 | -3.70110E-05 | 6.83450E-07 | -3.02120E-09 | 2.46618E-10 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 0 | 0 | 1.17244E-04 | -8.38655E-06 | 1.65241E-07 | -1.06775E-09 | -1.37007E+00 | -1.16760E+00 | -1.02288E+00 | -1.01363E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ang_y | full vertical angle of view, twice the angle of the middle ray behind surface 21 | (0, 1.56) | 18.8 | deg | 0.3 | printed | text, angle of view |
| ang_x | full horizontal angle of view, twice the angle of the middle ray behind surface 21 | (2.496, 0) | 35.5 | deg | 0.3 | printed | text, angle of view |
| ang_d | full diagonal angle of view, twice the angle of the middle ray behind surface 21 | (2.496, 1.56) | 40.0 | deg | 0.3 | printed | text, angle of view |
| mag_relay | magnification of surfaces 1 to 13, paraxial | object at the display | 1.96 |  | 0.015 | printed | table 32 |
| ratio_a | distance from surface 8 to 10 over the distance from surface 3 to 13 |  | 0.57 |  | 0.011 | printed | table 32 |
| ratio_b | distance from surface 14 to 19 over the distance from surface 3 to 19 |  | 0.37 |  | 0.011 | printed | table 32 |
| ratio_c | distance from surface 16 to 19 over the distance from surface 3 to 13 |  | 0.40 |  | 0.011 | printed | table 32 |
| pos_1 | place of the inner picture, measured from surface 14, over the diagonal 5.89 | paraxial, in air | -0.22 |  | 0.011 | printed | table 32 |

## Printed but not compared

- The ratios with Rp, Rn and Sag: they describe only the shape of surface 14.
- Lateral aberrations: only as curves in figures. They were calculated with an ideal lens of 17 mm
  focal length behind the light guide.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The angles come out as 18.92, 35.49 and 40.23 deg. Behind surface 21 the rays of one
  display point, in a beam about 0.7 to 0.8 mm wide, fan out from their best common point by less
  than 0.2 arc minutes (rms).
- Two misprints were corrected. Table 28 prints A8 of surface 12 as "4.252$SE-06", read as
  4.25285E-06. Table 30 prints the third coefficient of surface 14 as -1.65241E-07, read as
  +1.65241E-07 as in examples 8 and 9, where the signs alternate. Example 6 prints a minus too, so
  the mistake is there twice. With both changes the angles and the sharpness are right, and without
  them the rays at the sides are lost.
- `mag_relay` is printed without the minus sign. The inner picture is upside down, so the
  magnification is negative.
- Table 30 heads the second column "AR_5". It must be AR_6.
- The virtual distance is very sensitive to rounding. The paraxial rays seem to come from 2.5 m in y
  and 27.7 m in x (in one direction they even meet behind the lens). The patent says 1 m, for the
  whole picture.
- `pos_1` is negative because the inner picture lies in front of surface 14. The text for examples 6
  to 9 (paragraph 239) says so too. An earlier place (paragraph 79) describes the sign the other way
  round.
- The real light guide folds the light many times and is unrolled here into one plate.
- The text (paragraph 266) calls the rear of the middle lens flat. The table prints an aspheric
  surface 15 with a radius of -55.552 mm, and that is used here.
