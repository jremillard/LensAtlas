# Ultra-short-throw projection lens with two freeform mirrors, f/2.4, example 3

- lens: US10809506B2/example-3
- source: US10809506B2
- example: Tables 9 to 13 in text.md
- type: projection lens with freeform mirrors
- elements: 6
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.4
- half_field_deg: 71
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a screen 466 to 769 mm away: six lenses behind three mirrors, two of them the
same freeform face. A real picture lies between the lenses and the mirrors. By FUJIFILM Corporation,
from the patent "Imaging optical system, projection display device, and imaging apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The light travels to the left behind the first and the third mirror. The patent counts the spaces
  the other way, so all radii, spaces and terms are turned round here.
- Freeform faces: the patent uses the absolute value of x in the terms. The table here holds for the
  half of the picture with object points at x <= 0: the light meets mirror 1 at x >= 0 and mirror 3
  at x <= 0, so the terms of mirror 3 with odd powers of x have the other sign. The other half is
  its mirror picture.
- Tilts and shifts: a coordinate break first moves the axes, then turns them about x. The printed
  shift is 17.3235 mm in y, the printed tilt 17.1861 degrees for mirrors 1 and 3.

## System

- Object at a distance of 580 from surface 1.
- Stop: surface 14.
- F-number 2.4 (at the display).
- Fields, object height in mm, as (x, y): (0, 234.2), (0.2, 739.9), (0, 1248.5), (-450.9, 741.3),
  (-900.6, 237.8), (-899.3, 739.4), (-903.8, 1252.2).
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | reference plane |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -61.3322461 | mirror | mirror 1, freeform |
| 4 | coordinate break |  | 0 |  |  |
| 5 | even asphere | -56.3846 | 58.8408 | mirror | mirror 2, asphere |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -77.1824591 | mirror | mirror 3, freeform |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | 94.8675 | -1.5694 | 1.8 / 29.84 | element 1 |
| 10 | sphere | -55.6831 | -6.1288 | air |  |
| 11 | sphere | 211.8505 | -4.1923 | 1.59551 / 39.24 | element 2 |
| 12 | sphere | 25.5797 | -23.7736 | air |  |
| 13 | sphere | -45.7566 | -1.4264 | 1.5168 / 64.2 | element 3 |
| 14 | sphere | infinity | -8.5845 | 1.5168 / 64.2 | stop inside element 3 |
| 15 | sphere | 52.2387 | -20.068 | air |  |
| 16 | sphere | -53.1537 | -5.5671 | 1.48749 / 70.44 | element 4 |
| 17 | sphere | 19.1651 | -9.9991 | 1.84666 / 23.78 | cemented, element 5 |
| 18 | sphere | 161.996 | -4.222 | air |  |
| 19 | sphere | 319.972 | -11.9995 | 1.8 / 29.84 | element 6 |
| 20 | sphere | 35.2861 | -12 | air |  |
| 21 | sphere | infinity | -26.05 | 1.5168 / 64.2 | prism |
| 22 | sphere | infinity | -0.2129 | air |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 2.3645550126 | -4.783977250778E-04 | 1.151413777505E-04 | -8.65025581651E-06 | -1.097205914881E-07 | 5.736370398905E-08 | -2.025454108394E-09 | -1.178216334947E-10 | 8.211042222998E-12 | 3.165825233105E-14 | -1.17477E-14 | 1.55249E-16 | 5.600776672226E-18 | -1.224866653374E-19 | 9.641261544125E-23 |

| term | surface 3 | surface 7 |
|---|---|---|
| K | 0 | 0 |
| x^0 y^1 | 0.02101 | 0.02101 |
| x^0 y^2 | -0.008592077 | -0.008592077 |
| x^0 y^3 | -2.0175227E-05 | -2.0175227E-05 |
| x^0 y^4 | -4.110613534E-07 | -4.110613534E-07 |
| x^0 y^5 | -6.610057957E-10 | -6.610057957E-10 |
| x^0 y^6 | -1.260847611E-10 | -1.260847611E-10 |
| x^0 y^7 | -1.957698428E-13 | -1.957698428E-13 |
| x^0 y^8 | 3.099289476E-14 | 3.099289476E-14 |
| x^0 y^9 | -1.414414792E-16 | -1.414414792E-16 |
| x^0 y^10 | -8.862296381E-18 | -8.862296381E-18 |
| x^1 y^1 | 5.869879512E-06 | -5.869879512E-06 |
| x^1 y^2 | -6.16517157E-07 | 6.16517157E-07 |
| x^1 y^3 | 4.381499086E-09 | -4.381499086E-09 |
| x^1 y^4 | 1.013747543E-09 | -1.013747543E-09 |
| x^1 y^5 | -1.505258089E-11 | 1.505258089E-11 |
| x^1 y^6 | -6.094501625E-13 | 6.094501625E-13 |
| x^1 y^7 | 8.879101087E-15 | -8.879101087E-15 |
| x^1 y^8 | 1.30153047E-16 | -1.30153047E-16 |
| x^1 y^9 | -1.545765831E-18 | 1.545765831E-18 |
| x^2 y^0 | -0.009010757 | -0.009010757 |
| x^2 y^1 | -2.633013056E-05 | -2.633013056E-05 |
| x^2 y^2 | -6.382460736E-07 | -6.382460736E-07 |
| x^2 y^3 | 4.268799665E-09 | 4.268799665E-09 |
| x^2 y^4 | -5.708230491E-10 | -5.708230491E-10 |
| x^2 y^5 | -2.684010114E-12 | -2.684010114E-12 |
| x^2 y^6 | 2.329835955E-13 | 2.329835955E-13 |
| x^2 y^7 | -2.69157892E-16 | -2.69157892E-16 |
| x^2 y^8 | -6.460963921E-17 | -6.460963921E-17 |
| x^3 y^0 | -2.591170353E-06 | 2.591170353E-06 |
| x^3 y^1 | 2.786566933E-07 | -2.786566933E-07 |
| x^3 y^2 | -8.501938311E-10 | 8.501938311E-10 |
| x^3 y^3 | -4.585561792E-10 | 4.585561792E-10 |
| x^3 y^4 | 2.40681281E-12 | -2.40681281E-12 |
| x^3 y^5 | 2.18948568E-13 | -2.18948568E-13 |
| x^3 y^6 | -3.948928828E-16 | 3.948928828E-16 |
| x^3 y^7 | -3.854784189E-17 | 3.854784189E-17 |
| x^4 y^0 | -3.31153138E-07 | -3.31153138E-07 |
| x^4 y^1 | -5.212732178E-09 | -5.212732178E-09 |
| x^4 y^2 | -4.302703814E-10 | -4.302703814E-10 |
| x^4 y^3 | 1.241686002E-11 | 1.241686002E-11 |
| x^4 y^4 | 2.278346386E-13 | 2.278346386E-13 |
| x^4 y^5 | -3.779887072E-15 | -3.779887072E-15 |
| x^4 y^6 | -1.30062433E-16 | -1.30062433E-16 |
| x^5 y^0 | 1.414110134E-08 | -1.414110134E-08 |
| x^5 y^1 | -2.130732294E-10 | 2.130732294E-10 |
| x^5 y^2 | 6.617225142E-13 | -6.617225142E-13 |
| x^5 y^3 | -1.714012138E-13 | 1.714012138E-13 |
| x^5 y^4 | 2.578956587E-15 | -2.578956587E-15 |
| x^5 y^5 | -1.210740156E-18 | 1.210740156E-18 |
| x^6 y^0 | -1.370896346E-09 | -1.370896346E-09 |
| x^6 y^1 | 1.477287439E-11 | 1.477287439E-11 |
| x^6 y^2 | -4.965450007E-14 | -4.965450007E-14 |
| x^6 y^3 | 5.544578068E-16 | 5.544578068E-16 |
| x^6 y^4 | -1.385656095E-16 | -1.385656095E-16 |
| x^7 y^0 | 6.125122965E-11 | -6.125122965E-11 |
| x^7 y^1 | -3.012339219E-13 | 3.012339219E-13 |
| x^7 y^2 | 6.683841049E-15 | -6.683841049E-15 |
| x^7 y^3 | 6.863043218E-20 | -6.863043218E-20 |
| x^8 y^0 | -1.627046538E-12 | -1.627046538E-12 |
| x^8 y^1 | 1.789326294E-15 | 1.789326294E-15 |
| x^8 y^2 | -1.05605568E-16 | -1.05605568E-16 |
| x^9 y^0 | 2.233251328E-14 | -2.233251328E-14 |
| x^9 y^1 | 6.04858396E-19 | -6.04858396E-19 |
| x^10 y^0 | -1.256750276E-16 | -1.256750276E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -17.3235 | 17.1861 | 0 | 0 | decenter first |
| 4 | 0 | -0.8360543 | -17.1861 | 0 | 0 | decenter first |
| 6 | 0 | -17.3235 | 17.1861 | 0 | 0 | decenter first |
| 8 | 0 | -5.7383014 | -17.1861 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle | angle of the middle ray against the axis in front of mirror 1 | object point (-903.8, 1252.2), corner of the display | 71 | degrees | 0.1 | printed | Table 10 in text.md |
| y | height y of the picture on the display | object point (0, 1248.5) | -10.16 | mm | 0.05 | printed | Text about figure 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mirrors 1 and 3 are the same freeform face, met twice.
- The table holds for the screen at 580 mm. For 465.7 and 768.7 mm the spaces between the mirrors
  are 59.1223 and 58.5518 mm, from the axis place of mirror 3 to element 1 75.4625 and 75.3982 mm,
  and between elements 1 and 2 6.0981 and 6.1623 mm.
- The middle rays of the display corner reach the screen at 71.0 degrees, half of the printed 142.0.
  The display is 14.52 by 8.16 mm with its middle 6.08 mm beside the axis; the screen points given
  as fields belong to its middle, edges and corners. The picture is sharp to 0.3 to 7 mm on the
  screen.
- The index of element 3 is printed without its Abbe number in front of the stop; it is the glass
  behind the stop, 1.5168 / 64.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
