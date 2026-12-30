# Lithography lens with beam splitter cube and concave mirror, 157 nm, NA 0.85, table 17

- lens: US7136220B2/table-17
- source: US7136220B2
- example: Tables 17 and 18, in text.md
- type: lithography, mirrors and lenses
- elements: 27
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
"Catadioptric reduction lens". A beam splitter cube sends the light to a concave mirror and lets it
out again to a second part of lenses. A picture is made in between. All lenses are of calcium
fluoride.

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
- Field: image heights up to 13.46.
- Image: surface 55, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 10 | 1.55840983 |  |
| 3 | sphere | infinity | 95 | air |  |
| 4 | sphere | infinity | 70 | 1.55840983 |  |
| 5 | sphere | infinity | -72 | mirror | plane mirror |
| 6 | sphere | infinity | -1.3 | air |  |
| 7 | sphere | -488.10441626 | -30.05 | 1.55840983 |  |
| 8 | sphere | 801.633259225 | -471.735414324 | air |  |
| 9 | sphere | 436.399395451 | -15 | 1.55840983 |  |
| 10 | even asphere | -2434.81680538 | -50.943835699 | air |  |
| 11 | sphere | 178.866365443 | -15 | 1.55840983 |  |
| 12 | sphere | 464.49631209 | -21.012439653 | air |  |
| 13 | sphere | 275.601125347 | 21.012439653 | mirror | concave mirror |
| 14 | sphere | 464.49631209 | 15 | 1.55840983 |  |
| 15 | sphere | 178.866365443 | 50.943835699 | air |  |
| 16 | even asphere | -2434.81680538 | 15 | 1.55840983 |  |
| 17 | sphere | 436.399395451 | 471.735414324 | air |  |
| 18 | sphere | 801.633259225 | 30.05 | 1.55840983 |  |
| 19 | sphere | -488.10441626 | 1.3 | air |  |
| 20 | sphere | infinity | 125 | 1.55840983 |  |
| 21 | sphere | infinity | 52 | air |  |
| 22 | sphere | infinity | -70 | mirror | plane mirror |
| 23 | even asphere | -427.846696583 | -13.914021393 | 1.55840983 |  |
| 24 | sphere | 7249.54372507 | -10.000000006 | air |  |
| 25 | sphere | infinity | -124.531705213 | air |  |
| 26 | sphere | 188.294011329 | -10.05 | 1.55840983 |  |
| 27 | sphere | -448.90086496 | -64.580019893 | air |  |
| 28 | sphere | -4743.07542704 | -28.116269532 | 1.55840983 |  |
| 29 | sphere | 298.689021823 | -1.3 | air |  |
| 30 | even asphere | -919.034947465 | -37.601624221 | 1.55840983 |  |
| 31 | sphere | 267.622393967 | -260.52526895 | air |  |
| 32 | even asphere | 755.277558968 | -10.05 | 1.55840983 |  |
| 33 | sphere | -179.040084221 | -19.322453112 | air |  |
| 34 | sphere | -296.257800023 | -35.298403549 | 1.55840983 |  |
| 35 | sphere | 498.527196124 | -8.974059777 | air |  |
| 36 | even asphere | -274.199774099 | -11.88701397 | 1.55840983 |  |
| 37 | sphere | -169.083655862 | -30.533101962 | air |  |
| 38 | sphere | -223.429669944 | -46.333114352 | 1.55840983 |  |
| 39 | sphere | 557.517932602 | 6.023651086 | air |  |
| 40 | sphere | infinity | -7.323651086 | air | stop |
| 41 | sphere | -180.272170909 | -39.940002425 | 1.55840983 |  |
| 42 | sphere | -1089.15761215 | -10.304626549 | air |  |
| 43 | even asphere | -3831.79504755 | -11.862731666 | 1.55840983 |  |
| 44 | sphere | -136.00478929 | -19.743546725 | air |  |
| 45 | sphere | -211.907674146 | -46.611908541 | 1.55840983 |  |
| 46 | sphere | 304.068165518 | -1.3 | air |  |
| 47 | sphere | -113.450260037 | -42.182471107 | 1.55840983 |  |
| 48 | sphere | -442.656876818 | -1.3 | air |  |
| 49 | sphere | -153.684144531 | -24.346083749 | 1.55840983 |  |
| 50 | sphere | -576.856700079 | -5.22600996 | air |  |
| 51 | even asphere | -429.648740736 | -31.89756352 | 1.55840983 |  |
| 52 | sphere | 1071.88452636 | -1.068 | air |  |
| 53 | sphere | infinity | -8.9 | 1.55840983 |  |
| 54 | sphere | infinity | -7.99992893 | air |  |
| 55 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 5.46327776E-09 | -1.30765283E-13 | 1.13332382E-19 | -5.00256292E-23 | -2.65077311E-27 |
| 16 | 0 | 5.46327776E-09 | -1.30765283E-13 | 1.13332382E-19 | -5.00256292E-23 | -2.65077311E-27 |
| 23 | 0 | 5.05252484E-09 | 1.15142312E-14 | 2.50216778E-18 | -1.9610323E-22 | 5.12365014E-26 |
| 30 | 0 | 8.39108946E-09 | -1.68189505E-14 | -6.43811475E-19 | -1.00430995E-23 | 5.3001092E-28 |
| 32 | 0 | 2.23694733E-09 | -1.121118E-12 | 4.82955102E-17 | -8.78536507E-22 | 2.21694481E-26 |
| 36 | 0 | 1.28171825E-08 | 3.67590616E-13 | -2.33985769E-17 | -2.02129247E-22 | -3.59444322E-26 |
| 43 | 0 | 2.72386542E-08 | -2.06072032E-12 | 1.1275627E-16 | -3.57576742E-21 | 8.75972852E-26 |
| 51 | 0 | 5.29485036E-08 | 2.55632939E-12 | -7.84971549E-16 | 8.73094078E-20 | -3.83247032E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.85. The one at the object is
  calculated with the magnification.
- Field: 26 mm x 7 mm on the wafer. Half the diagonal is 13.46 mm.
- Straight drawing: the patent folds the light with a beam splitter cube and a mirror. The table
  is drawn straight, so they are plane mirror rows without the angle.
- Stop: the table does not mark it. Surface 40 is the plane at which the other tables of the
  patent print the aperture stop.
- Misprint: the patent prints the term A12 of surface 51 without a minus sign. -3.83247032E-24 is
  used. The whole picture is sharp with it (rays traced from object points up to the edge); as
  printed it is blurred away from the axis.
- With NA 0.85 the path difference on the axis is 0.02 of a wavelength (0.34 as printed).
- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: A12 of surface 51 is printed as 3.8324703E-24. With a minus sign the blur at
  the edge of the field is 0.06 um, as printed 15 um.
