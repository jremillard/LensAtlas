# Lithography lens with beam splitter cube and concave mirror, 157 nm, NA 0.85, table 13

- lens: US7136220B2/table-13
- source: US7136220B2
- example: Tables 13 and 14, in text.md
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

- Object at a distance of 38 from surface 1.
- Stop: surface 43.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 13.46.
- Image: surface 56, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | 1.5584098 |  |
| 2 | sphere | infinity | 23.9182042 | air |  |
| 3 | sphere | 199.53773 | 14.7613559 | 1.5584098 |  |
| 4 | even asphere | 443.737791 | 67 | air |  |
| 5 | sphere | infinity | 62.4014594 | 1.5584098 |  |
| 6 | sphere | infinity | -62.4014594 | mirror | plane mirror |
| 7 | sphere | infinity | -343.592135 | air |  |
| 8 | sphere | 316.106238 | -11.2495751 | 1.5584098 |  |
| 9 | sphere | 7442.25424 | -29.5389704 | air |  |
| 10 | sphere | 263.732452 | -12.4062728 | 1.5584098 |  |
| 11 | even asphere | 868.481615 | -29.7271563 | air |  |
| 12 | sphere | 257.440457 | 29.7271563 | mirror | concave mirror |
| 13 | even asphere | 868.481615 | 12.4062728 | 1.5584098 |  |
| 14 | sphere | 263.732452 | 29.5389704 | air |  |
| 15 | sphere | 7442.25424 | 11.2495751 | 1.5584098 |  |
| 16 | sphere | 316.106238 | 343.592135 | air |  |
| 17 | sphere | infinity | 62.4014594 | 1.5584098 |  |
| 18 | sphere | infinity | 48.3389459 | 1.5584098 |  |
| 19 | sphere | infinity | 27.8212813 | air |  |
| 20 | sphere | infinity | -36.8195842 | mirror | plane mirror |
| 21 | sphere | 2244.00361 | -11.9622074 | 1.5584098 |  |
| 22 | sphere | 323.699837 | -24.2334625 | air |  |
| 23 | sphere | infinity | -15 | air |  |
| 24 | sphere | infinity | -206.21224 | air |  |
| 25 | sphere | -1160.91962 | -33.7014498 | 1.5584098 |  |
| 26 | sphere | 300.594054 | -1 | air |  |
| 27 | sphere | -219.885206 | -36.8104663 | 1.5584098 |  |
| 28 | sphere | 7994.35656 | -56.4609011 | air |  |
| 29 | sphere | 381.114895 | -10 | 1.5584098 |  |
| 30 | even asphere | -333.173618 | -1 | air |  |
| 31 | sphere | -178.904178 | -10 | 1.5584098 |  |
| 32 | sphere | -122.043438 | -163.650668 | air |  |
| 33 | even asphere | -313.643263 | -10 | 1.5584098 |  |
| 34 | sphere | -353.057551 | -15.3454138 | air |  |
| 35 | sphere | -3818.53291 | -27.7550033 | 1.5584098 |  |
| 36 | sphere | 294.000625 | -1 | air |  |
| 37 | sphere | -195.839742 | -10 | 1.5584098 |  |
| 38 | sphere | -120.571402 | -27.450978 | air |  |
| 39 | sphere | -166.243416 | -25.6638894 | 1.5584098 |  |
| 40 | sphere | -419.897331 | -1 | air |  |
| 41 | sphere | -164.509546 | -26.839102 | 1.5584098 |  |
| 42 | sphere | -511.73869 | -6.37790161 | air |  |
| 43 | sphere | infinity | -6.57762033 | air | stop |
| 44 | even asphere | 6713.18337 | -13.2328396 | 1.5584098 |  |
| 45 | sphere | -166.548553 | -35.8956742 | air |  |
| 46 | sphere | -2733.51846 | -23.0995075 | 1.5584098 |  |
| 47 | sphere | 292.750519 | -1 | air |  |
| 48 | sphere | -122.412324 | -51.6650342 | 1.5584098 |  |
| 49 | even asphere | -4516.08116 | -3.05819652 | air |  |
| 50 | sphere | -100.913352 | -47.5106798 | 1.5584098 |  |
| 51 | even asphere | -279.584872 | -1 | air |  |
| 52 | sphere | -183.616913 | -30.6871732 | 1.5584098 |  |
| 53 | even asphere | 964.119118 | -2.8410917 | air |  |
| 54 | sphere | infinity | -10 | 1.5584098 |  |
| 55 | sphere | infinity | -9.76056889 | air |  |
| 56 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -8.2674 | 9.69547396E-09 | 3.85084728E-13 | 9.5528551E-18 | -6.58796063E-23 | 2.79275677E-26 |
| 11 | -0.3754 | 8.42845132E-09 | -7.5051569E-14 | 2.22413384E-18 | -3.53515885E-23 | 7.39923488E-28 |
| 13 | -0.3754 | 8.42845132E-09 | -7.5051569E-14 | 2.22413384E-18 | -3.53515885E-23 | 7.39923488E-28 |
| 30 | 0.5601 | -1.14959532E-08 | 3.08629311E-13 | 2.07236702E-17 | 5.8665066E-22 | 6.1360708E-26 |
| 33 | 0.2868 | 6.67207953E-11 | -4.9780375E-13 | 4.80489318E-19 | -1.38204305E-22 | 1.94531348E-26 |
| 44 | 2091.5439 | 3.13012283E-08 | -5.72008907E-13 | -1.3110828E-17 | -8.09547547E-22 | 8.5232343E-26 |
| 49 | -5.8397 | 1.10477666E-08 | 2.52775507E-13 | -1.68731533E-16 | -1.19380083E-21 | 3.87096991E-25 |
| 51 | 3.4377 | -2.63399373E-07 | -8.30418097E-12 | -4.51222485E-15 | 9.13574688E-21 | -1.71880756E-22 |
| 53 | 101.721 | -3.76207378E-08 | -3.45079172E-11 | 2.0730087E-14 | -7.25288582E-18 | 6.5376858E-22 |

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
- Straight drawing: the patent folds the light with a beam splitter cube and a mirror. The table is
  drawn straight, so they are plane mirror rows without the angle.
- With NA 0.85 the path difference on the axis is 0.027 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
