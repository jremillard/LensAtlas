# Lithography lens with a concave mirror, 157 nm, NA 0.85, table 5

- lens: US7046459B1/table-5
- source: US7046459B1
- example: Tables 5 and 6, in text.md
- type: lithography, mirrors and lenses
- elements: 26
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
- Stop: surface 41.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 13.29.
- Image: surface 56, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | infinity | 10 | 1.55840983 |  |
| 3 | sphere | 5026.710952835 | 75 | air |  |
| 4 | sphere | infinity | 0 | mirror | plane mirror |
| 5 | sphere | infinity | -20 | air |  |
| 6 | sphere | -439.905693862 | -16.659146566 | 1.55840983 |  |
| 7 | even asphere | -1227.077239621 | -235.597223752 | air |  |
| 8 | sphere | -332.609004891 | -31.053281395 | 1.55840983 |  |
| 9 | even asphere | -1364.837845865 | -348.426916458 | air |  |
| 10 | sphere | 229.186806761 | -15 | 1.55840983 |  |
| 11 | even asphere | 887.413575492 | -31.26363898 | air |  |
| 12 | sphere | 216.344731322 | -15 | 1.55840983 |  |
| 13 | sphere | 790.516839756 | -30.670238662 | air |  |
| 14 | sphere | infinity | 0 | air |  |
| 15 | sphere | 263.712437622 | 30.670238662 | mirror | concave mirror |
| 16 | sphere | 790.516839756 | 15 | 1.55840983 |  |
| 17 | sphere | 216.344731322 | 31.26363898 | air |  |
| 18 | even asphere | 887.413575492 | 15 | 1.55840983 |  |
| 19 | sphere | 229.186806761 | 348.426916458 | air |  |
| 20 | even asphere | -1364.837845865 | 31.053281395 | 1.55840983 |  |
| 21 | sphere | -332.609004891 | 189.538500863 | air |  |
| 22 | sphere | infinity | 46.058722888 | air |  |
| 23 | even asphere | -1227.077239621 | 16.659146566 | 1.55840983 |  |
| 24 | sphere | -439.905693862 | 6 | air |  |
| 25 | sphere | infinity | 0 | air |  |
| 26 | sphere | infinity | -115 | mirror | plane mirror |
| 27 | even asphere | -212.662385283 | -22.778170611 | 1.55840983 |  |
| 28 | sphere | -432.949306418 | -155.24319564 | air |  |
| 29 | even asphere | -318.114733079 | -10.05 | 1.55840983 |  |
| 30 | sphere | -191.852799771 | -21.217161109 | air |  |
| 31 | sphere | -331.301477346 | -31.570249605 | 1.55840983 |  |
| 32 | sphere | 2124.025016182 | -207.873414147 | air |  |
| 33 | even asphere | -395.650873441 | -10.05 | 1.55840983 |  |
| 34 | sphere | -184.084319968 | -25.339352066 | air |  |
| 35 | sphere | -319.412585638 | -33.132340364 | 1.55840983 |  |
| 36 | sphere | 2163.174178952 | -19.127133631 | air |  |
| 37 | even asphere | -243.32352075 | -16.80525498 | 1.55840983 |  |
| 38 | sphere | -173.493891489 | -31.644469974 | air |  |
| 39 | sphere | -274.550369516 | -39.001812657 | 1.55840983 |  |
| 40 | sphere | 1244.464415898 | -6.691446193 | air |  |
| 41 | sphere | infinity | 1.172094906 | air | stop |
| 42 | sphere | -246.065124291 | -57.874649366 | 1.55840983 |  |
| 43 | sphere | 333.21549648 | -10.324475387 | air |  |
| 44 | even asphere | 383.8347557 | -10.054453042 | 1.55840983 |  |
| 45 | sphere | -204.094348018 | -17.053820466 | air |  |
| 46 | sphere | -336.356939295 | -48.122339665 | 1.55840983 |  |
| 47 | sphere | 337.425785903 | -1.3 | air |  |
| 48 | sphere | -130.740070948 | -34.419792171 | 1.55840983 |  |
| 49 | sphere | -447.199083795 | -1.3 | air |  |
| 50 | sphere | -215.538969564 | -39.296931919 | 1.55840983 |  |
| 51 | sphere | -623.875242709 | -3.898956916 | air |  |
| 52 | even asphere | -160.56040932 | -33.993438695 | 1.55840983 |  |
| 53 | sphere | -2605.444962161 | -0.968 | air |  |
| 54 | sphere | infinity | -8.9 | 1.55840983 |  |
| 55 | sphere | infinity | -7.999812087 | air |  |
| 56 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 8.50480567E-10 | 8.98169429E-15 | 3.37190756E-18 | -2.82915328E-22 | 1.33135574E-26 |
| 9 | 0 | -3.75825637E-10 | 4.71635546E-14 | 9.6097705E-19 | -4.45399898E-23 | 5.78346662E-28 |
| 11 | 0 | 6.40869565E-09 | -1.22587415E-13 | 6.09118908E-19 | 7.01223838E-23 | -6.87334245E-27 |
| 18 | 0 | 6.40869565E-09 | -1.22587415E-13 | 6.09118908E-19 | 7.01223838E-23 | -6.87334245E-27 |
| 20 | 0 | -3.75825637E-10 | 4.71635546E-14 | 9.6097705E-19 | -4.45399898E-23 | 5.78346662E-28 |
| 23 | 0 | 8.50480567E-10 | 8.98169429E-15 | 3.37190756E-18 | -2.82915328E-22 | 1.33135574E-26 |
| 27 | 0 | 9.23427232E-09 | 1.07124765E-13 | 4.81193386E-18 | -1.77351539E-22 | 9.82371797E-27 |
| 29 | 0 | 1.56983387E-09 | -2.14062391E-14 | 8.09568422E-20 | -8.86706024E-23 | -2.56167279E-27 |
| 33 | 0 | -2.41774338E-10 | -3.87939578E-13 | 3.42721958E-18 | -1.05836179E-22 | 1.25053872E-26 |
| 37 | 0 | 7.63364548E-09 | 1.34366755E-13 | -2.83778485E-18 | 1.47596012E-22 | -2.94427311E-26 |
| 44 | 0 | 2.348528E-08 | -1.31892355E-12 | 5.26131762E-17 | -1.63444406E-21 | 4.26830917E-26 |
| 52 | 0 | 2.52923104E-08 | 9.72529301E-12 | 1.44043053E-15 | 7.33261592E-20 | -2.47852205E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.85. The one at the object is
  calculated with the magnification.
- Field: 26 mm x 5.5 mm on the wafer. Half the diagonal is 13.29 mm.
- Field and numerical aperture: the text gives them for the first embodiment.
- Straight drawing: the patent folds the light with plane mirrors. The table is drawn straight, so
  they are plane mirror rows without the angle.
- Stop: neither text nor table marks it. Surface 41 is a plane without glass in the second part,
  where the light beam is widest, so it is taken.
- Misprint: the patent prints the term A12 of surface 27 with the exponent e-026. e-027 is used.
  The whole picture is sharp with it (rays traced from object points up to the edge); as printed
  it is blurred away from the axis.
- With NA 0.85 the path difference on the axis is 0.03 of a wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: A12 of surface 27 is printed as -9.82371797E-026. With E-27 the blur at the
  edge of the field is 0.16 um, as printed 17 um.
