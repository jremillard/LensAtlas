# Lithography lens with a concave mirror, 157 nm, NA 0.85, table 7

- lens: US7046459B1/table-7
- source: US7046459B1
- example: Tables 7 and 8, in text.md
- type: lithography, mirrors and lenses
- elements: 24
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.85
- wavelength_um: 0.15763
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Carl Zeiss, from the patent
"Catadioptric reduction lens". Two plane mirrors send the light to a concave mirror and on to a
second part of lenses. A picture is made in between. All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 38 from surface 1.
- Stop: surface 40.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 13.29.
- Image: surface 55, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 10 | 1.55840983 |  |
| 3 | sphere | infinity | 75 | air |  |
| 4 | sphere | infinity | 0 | mirror | plane mirror |
| 5 | sphere | infinity | -30 | air |  |
| 6 | sphere | 879.406688064 | -10.05 | 1.55840983 |  |
| 7 | even asphere | 1000 | -59.850818837 | air |  |
| 8 | sphere | -319.617400328 | -33.615258304 | 1.55840983 |  |
| 9 | even asphere | 2809.76635731 | -438.648649357 | air |  |
| 10 | sphere | 260.166519217 | -15 | 1.55840983 |  |
| 11 | even asphere | 6721.41987144 | -35.297487665 | air |  |
| 12 | sphere | 218.405156771 | -15 | 1.55840983 |  |
| 13 | sphere | 574.007782678 | -28.33445579 | air |  |
| 14 | sphere | 253.979438343 | 28.33445579 | mirror | concave mirror |
| 15 | sphere | 574.007782678 | 15 | 1.55840983 |  |
| 16 | sphere | 218.405156771 | 35.297487665 | air |  |
| 17 | even asphere | 6721.41987144 | 15 | 1.55840983 |  |
| 18 | sphere | 260.166519217 | 438.648649357 | air |  |
| 19 | even asphere | 2809.76635731 | 33.615258304 | 1.55840983 |  |
| 20 | sphere | -319.617400328 | 29.999999996 | air |  |
| 21 | sphere | infinity | 29.850818837 | air |  |
| 22 | even asphere | 1000 | 10.05 | 1.55840983 |  |
| 23 | sphere | 879.406688064 | 16 | air |  |
| 24 | sphere | infinity | 0 | mirror | plane mirror |
| 25 | sphere | infinity | -115 | air |  |
| 26 | even asphere | -387.516557345 | -27.129832704 | 1.55840983 |  |
| 27 | sphere | 1263.02211069 | -186.102394066 | air |  |
| 28 | even asphere | -690.628264639 | -15 | 1.55840983 |  |
| 29 | sphere | -407.7433391 | -35.246393088 | air |  |
| 30 | sphere | 383.731173821 | -19.625368283 | 1.55840983 |  |
| 31 | sphere | 238.682085408 | -83.913320483 | air |  |
| 32 | even asphere | -271.062478143 | -15 | 1.55840983 |  |
| 33 | sphere | -178.866464554 | -22.496635875 | air |  |
| 34 | sphere | -345.905496963 | -20.72065656 | 1.55840983 |  |
| 35 | even asphere | -1260.80649459 | -50.572205465 | air |  |
| 36 | sphere | -213.788545494 | -15 | 1.55840983 |  |
| 37 | sphere | -161.61613157 | -28.162893461 | air |  |
| 38 | sphere | -243.376245979 | -30.05 | 1.55840983 |  |
| 39 | sphere | -997.537713559 | -27.999119709 | air |  |
| 40 | sphere | infinity | 19.378976338 | air | stop |
| 41 | sphere | -221.59659719 | -60.366867301 | 1.55840983 |  |
| 42 | sphere | 290.352439402 | -4.505755739 | air |  |
| 43 | even asphere | 331.650505057 | -11.520989587 | 1.55840983 |  |
| 44 | sphere | -175.08196931 | -17.226011022 | air |  |
| 45 | sphere | -271.11842404 | -46.85103786 | 1.55840983 |  |
| 46 | sphere | 412.187641571 | -1.3 | air |  |
| 47 | sphere | -190.292990072 | -32.533359707 | 1.55840983 |  |
| 48 | sphere | -1363.8844355 | -1.3 | air |  |
| 49 | sphere | -131.363968136 | -69.593490888 | 1.55840983 |  |
| 50 | sphere | -426.297130976 | -1.3 | air |  |
| 51 | even asphere | -149.214456329 | -35.314668184 | 1.55840983 |  |
| 52 | sphere | 1336.99908964 | -0.968 | air |  |
| 53 | sphere | infinity | -8.9 | 1.55840983 |  |
| 54 | sphere | infinity | -7.999721037 | air |  |
| 55 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 4.68414771E-09 | -6.62163091E-14 | 2.76086815E-18 | -2.63086545E-22 | 1.2170173E-26 |
| 9 | 0 | -8.49526728E-09 | 1.46991649E-13 | -9.19545284E-19 | -4.08494369E-23 | 8.0396533E-28 |
| 11 | 0 | 1.29135127E-08 | -3.5661682E-13 | 5.64444758E-18 | -1.13779482E-22 | -2.14851239E-27 |
| 17 | 0 | 1.29135127E-08 | -3.5661682E-13 | 5.64444758E-18 | -1.13779482E-22 | -2.14851239E-27 |
| 19 | 0 | -8.49526728E-09 | 1.46991649E-13 | -9.19545284E-19 | -4.08494369E-23 | 8.0396533E-28 |
| 22 | 0 | 4.68414771E-09 | -6.62163091E-14 | 2.76086815E-18 | -2.63086545E-22 | 1.2170173E-26 |
| 26 | 0 | 4.2783709E-09 | 9.41323539E-15 | 3.42176064E-18 | -2.39037414E-22 | 7.66478348E-27 |
| 28 | 0 | 4.90943141E-09 | 2.76604959E-13 | -2.16077961E-18 | -2.14444839E-22 | 4.07346973E-27 |
| 32 | 0 | 5.54139264E-09 | 2.2967606E-13 | -6.6165736E-18 | -7.83287256E-23 | 4.36222467E-26 |
| 35 | 0 | -1.04122178E-08 | 5.20818328E-13 | -1.0359361E-18 | -4.02283381E-22 | 5.79141963E-26 |
| 43 | 0 | 2.5015959E-08 | -1.47677195E-12 | 6.69283996E-17 | -2.42823961E-21 | 5.9300014E-26 |
| 51 | 0 | 1.03707501E-07 | 1.08890239E-11 | 2.15614036E-16 | -9.4244434E-21 | -5.86112148E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.85. The one at the object is
  calculated with the magnification.
- Misprints: the patent prints the index 1.8 for the space behind surface 29, which is air,
  1.55840883 for the lens at surface 30 and 1.55040983 for the lens at surface 6 (all other lenses
  have 1.55840983). 1 and 1.55840983 are used.
- Field: 26 mm x 5.5 mm on the wafer. Half the diagonal is 13.29 mm.
- Field and numerical aperture: the text gives them for the first embodiment.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Stop: neither text nor table marks it. Surface 40 is a plane without glass in the second part,
  where the light beam is widest, so it is taken.
- With these corrections the path difference on the axis at NA 0.85 is 0.08 of a wavelength, and
  rays traced from object points up to the edge give a sharp picture, so the rest of the table is
  right.
- The table was read by an AI from the text of the patent and traced before it was taken.
