# Lithography lens with a concave mirror, 193 nm, NA 0.6, example 2

- lens: US6208473B1/table-2
- source: US6208473B1
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Nikon, from the patent
"Catadioptric projection lens". A plane mirror and a beam splitter cube send the light to a concave
mirror. Lenses of quartz and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.

## System

- Object at a distance of 61.9347 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.15.
- Field: not given in the text.
- Image: surface 52, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -179.5776 | 20 | 1.56033 |  |
| 2 | sphere | -282.5988 | 0.5 | air |  |
| 3 | sphere | 454.165 | 22.901 | 1.56033 |  |
| 4 | sphere | -252.3208 | 5.836 | air |  |
| 5 | sphere | 233.6302 | 20 | 1.56033 |  |
| 6 | sphere | 1110.1931 | 33.789 | air |  |
| 7 | sphere | -303.6817 | 20 | 1.56033 |  |
| 8 | sphere | 181.8725 | 19.204 | air |  |
| 9 | sphere | -270.4288 | 20 | 1.50146 |  |
| 10 | sphere | 21100.7147 | 17.698 | air |  |
| 11 | sphere | -148.2217 | 20 | 1.56033 |  |
| 12 | sphere | -849.3763 | 24.229 | air |  |
| 13 | sphere | -286.5078 | 20 | 1.56033 |  |
| 14 | sphere | -206.8107 | 0.5 | air |  |
| 15 | sphere | 772.3575 | 36.184 | 1.56033 |  |
| 16 | sphere | -275.2952 | 0.5 | air |  |
| 17 | sphere | -588.4319 | 20 | 1.56033 |  |
| 18 | sphere | -280.6383 | 5.486 | air |  |
| 19 | sphere | -240.2882 | 20 | 1.56033 |  |
| 20 | sphere | -450.1379 | 0.5 | air |  |
| 21 | sphere | -6350.6655 | 20 | 1.56033 |  |
| 22 | sphere | -631.0481 | 100 | air |  |
| 23 | sphere | infinity | -270 | mirror | plane mirror or 45 degree face |
| 24 | sphere | infinity | -110 | 1.56033 |  |
| 25 | sphere | infinity | 110 | mirror | plane mirror or 45 degree face |
| 26 | sphere | infinity | 37.334 | air |  |
| 27 | sphere | -202.0637 | 20 | 1.56033 |  |
| 28 | sphere | -353.9158 | 0.5 | air |  |
| 29 | sphere | -571.0735 | -0.5 | mirror | concave mirror |
| 30 | sphere | -353.9158 | -20 | 1.56033 |  |
| 31 | sphere | -202.0637 | -37.334 | air |  |
| 32 | sphere | infinity | -110 | 1.56033 |  |
| 33 | sphere | infinity | -110 | 1.56033 |  |
| 34 | sphere | infinity | -10 | air |  |
| 35 | sphere | infinity | -5 | air | stop |
| 36 | sphere | -192.8373 | -31.424 | 1.56033 |  |
| 37 | sphere | -665.8447 | -12.739 | air |  |
| 38 | sphere | 1564.0875 | -35 | 1.56033 |  |
| 39 | sphere | -250.0795 | -19.121 | air |  |
| 40 | sphere | -407.4761 | -35 | 1.50146 |  |
| 41 | sphere | 617.7314 | -0.5 | air |  |
| 42 | sphere | -231.8625 | -35 | 1.50146 |  |
| 43 | sphere | 13701.5774 | -5.993 | air |  |
| 44 | sphere | -127.4513 | -26.172 | 1.50146 |  |
| 45 | sphere | -2284.2542 | -5.838 | air |  |
| 46 | sphere | 571.761 | -23.983 | 1.56033 |  |
| 47 | sphere | -342.8918 | -0.5 | air |  |
| 48 | sphere | -213.0073 | -45 | 1.56033 |  |
| 49 | sphere | 1139.9867 | -3.123 | air |  |
| 50 | sphere | -429.231 | -20 | 1.56033 |  |
| 51 | sphere | -3000 | -17 | air |  |
| 52 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints 50 for the distance of the object, as in working example 1. The
  printed magnification and image distance follow only with 61.9347, and then the light on the axis
  meets exactly in one point. This calculated value is used.
- Straight drawing: the patent folds the light with a beam splitter cube. The table is drawn
  straight, so its 45 degree face is a plane mirror row without the angle.
- Field: a slit of 25 mm x 6 mm is printed. The text does not make clear whether it is on the mask
  or on the wafer.
- With this correction the path difference on the axis at NA 0.6 is 0.024 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
