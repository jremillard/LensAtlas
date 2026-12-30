# Lithography lens with beam splitter cube and concave mirror, 157 nm, NA 0.85, table 9

- lens: US7136220B2/table-9
- source: US7136220B2
- example: Tables 9 and 10, in text.md
- type: lithography, mirrors and lenses
- elements: 28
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

- Object at a distance of 36 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 13.46.
- Image: surface 54, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | 1.55840983 |  |
| 2 | sphere | infinity | 60 | air |  |
| 3 | sphere | infinity | 50 | 1.55840983 |  |
| 4 | sphere | infinity | -50 | mirror | plane mirror |
| 5 | sphere | infinity | -5 | air |  |
| 6 | sphere | -332.58543 | -22.3583259 | 1.55840983 |  |
| 7 | sphere | -22454.8684 | -450.835057 | air |  |
| 8 | sphere | 286.59349 | -15 | 1.55840983 |  |
| 9 | even asphere | 1215.99013 | -32.4762714 | air |  |
| 10 | sphere | 222.86479 | -15 | 1.55840983 |  |
| 11 | sphere | 788.820186 | -32.0529617 | air |  |
| 12 | sphere | 259.09315 | 32.0529617 | mirror | concave mirror |
| 13 | sphere | 788.820186 | 15 | 1.55840983 |  |
| 14 | sphere | 222.86479 | 32.4762714 | air |  |
| 15 | even asphere | 1215.99013 | 15 | 1.55840983 |  |
| 16 | sphere | 286.59349 | 450.835055 | air |  |
| 17 | sphere | -22454.8684 | 22.3583259 | 1.55840983 |  |
| 18 | sphere | -332.58543 | 5 | air |  |
| 19 | sphere | infinity | 50 | 1.55840983 |  |
| 20 | sphere | infinity | 50 | 1.55840983 |  |
| 21 | sphere | infinity | 70 | air |  |
| 22 | sphere | infinity | -60 | mirror | plane mirror |
| 23 | sphere | -246.798658 | -25.384365 | 1.55840983 |  |
| 24 | even asphere | -835.592238 | -33.6631832 | air |  |
| 25 | sphere | 440.218287 | -18.008239 | 1.55840983 |  |
| 26 | sphere | 423.205967 | -79.9067472 | air |  |
| 27 | sphere | -567.883746 | -30.05 | 1.55840983 |  |
| 28 | even asphere | -321.681993 | -18.1933939 | air |  |
| 29 | sphere | -904.592152 | -23.3244222 | 1.55840983 |  |
| 30 | sphere | 763.411474 | -245.513171 | air |  |
| 31 | even asphere | -565.688258 | -30.05 | 1.55840983 |  |
| 32 | sphere | -193.227636 | -12.2512368 | air |  |
| 33 | sphere | -241.997278 | -38.6061659 | 1.55840983 |  |
| 34 | sphere | 4544.07315 | -14.2984402 | air |  |
| 35 | even asphere | -296.820934 | -17.5884258 | 1.55840983 |  |
| 36 | sphere | -175.336055 | -27.2650443 | air |  |
| 37 | sphere | -237.489172 | -38.4115826 | 1.55840983 |  |
| 38 | sphere | 49242.8835 | -22.8600569 | air |  |
| 39 | sphere | infinity | 8.96284367 | air | stop |
| 40 | sphere | -253.223278 | -57.4530826 | 1.55840983 |  |
| 41 | sphere | 314.497244 | -7.27683613 | air |  |
| 42 | even asphere | 333.502401 | -18.5574246 | 1.55840983 |  |
| 43 | sphere | -167.175913 | -18.1862897 | air |  |
| 44 | sphere | -240.395345 | -51.0585724 | 1.55840983 |  |
| 45 | sphere | 324.77248 | -1.3 | air |  |
| 46 | sphere | -144.34532 | -36.8561013 | 1.55840983 |  |
| 47 | sphere | -454.324516 | -1.3 | air |  |
| 48 | sphere | -214.719835 | -36.7468454 | 1.55840983 |  |
| 49 | sphere | -973.887507 | -1.3 | air |  |
| 50 | even asphere | -169.387388 | -48.9110178 | 1.55840983 |  |
| 51 | sphere | 1128.5309 | -1.2 | air |  |
| 52 | sphere | infinity | -10 | 1.55840983 |  |
| 53 | sphere | infinity | -8 | air |  |
| 54 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | 1.04640884E-08 | -2.57475601E-13 | 3.06797772E-18 | 1.94870443E-23 | -7.46385558E-27 |
| 15 | 0 | 1.04640884E-08 | -2.57475601E-13 | 3.06797772E-18 | 1.94870443E-23 | -7.46385558E-27 |
| 24 | 0 | -7.13990574E-09 | -1.35264655E-14 | 6.48624293E-19 | -5.62509028E-23 | 2.5965246E-27 |
| 28 | 0 | -7.95254514E-09 | -7.80452867E-14 | -2.43223099E-18 | 4.92409344E-23 | -4.19810623E-27 |
| 31 | 0 | 4.10975771E-09 | -2.73153196E-13 | 7.14198196E-18 | -1.61807189E-22 | 9.86703826E-27 |
| 35 | 0 | 7.00310825E-09 | 1.20244435E-13 | -3.51580138E-18 | 3.42245084E-22 | -3.11947273E-26 |
| 42 | 0 | 1.80096458E-08 | -1.33625616E-12 | 6.82498346E-17 | -2.64540518E-21 | 7.09932519E-26 |
| 50 | 0 | 6.42495703E-08 | 5.84775613E-12 | 2.04866458E-16 | -3.87301369E-20 | 7.97241968E-25 |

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
- Misprint: the patent prints the exponent of the term A10 of surface 24 as E-231. E-23 is used.
  The whole picture is sharp with it (rays traced from object points up to the edge); as printed
  it is blurred away from the axis.
- With NA 0.85 the path difference on the axis is 0.025 of a wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: A10 of surface 24 is printed as -5.62509028E-231. With E-23 the blur at the
  edge of the field is 0.17 um, without the term 2.7 um.
