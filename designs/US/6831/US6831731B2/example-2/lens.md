# Lithography lens with a concave mirror for 157 nm, NA 0.84

- lens: US6831731B2/example-2
- source: US6831731B2
- example: Working example 2, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 25
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.84
- wavelength_um: 0.1576244
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. The light goes through a few lenses to a
concave mirror and back, and makes images on the way. Two flat mirrors turn it to the last group of
lenses, which focuses it on the wafer. All lenses are of calcium fluoride. The patent turns the
crystals of the lenses against each other so that they do not split the light by its polarization.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.624 nm, the wavelength of the patent: CaF2 1.5593067.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 134.0611 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.21.
- Field: image heights up to 13.7.
- Image: surface 57, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 262.9619 | 50 | CaF2 |  |
| 2 | sphere | -690.2912 | 114.9165 | air |  |
| 3 | even asphere | -599.9988 | 18 | CaF2 |  |
| 4 | sphere | -750 | 1 | air |  |
| 5 | sphere | -3025 | 27.9713 | CaF2 |  |
| 6 | sphere | -244.8589 | 43.6281 | air |  |
| 7 | sphere | 114.5751 | 28.3042 | CaF2 |  |
| 8 | even asphere | 175.8195 | 92.192 | air |  |
| 9 | sphere | -109.5355 | 45.7658 | CaF2 |  |
| 10 | sphere | 997.5337 | 10.1935 | air |  |
| 11 | sphere | -331.5471 | 44.1807 | CaF2 |  |
| 12 | sphere | -131.723 | 43.683 | air |  |
| 13 | sphere | -1519.91 | 38.6864 | CaF2 |  |
| 14 | sphere | -166.0874 | 44.0031 | air |  |
| 15 | sphere | 508.0358 | 27.8372 | CaF2 |  |
| 16 | sphere | -487.9084 | 8.7669 | air |  |
| 17 | sphere | 265.5991 | 22.9898 | CaF2 |  |
| 18 | even asphere | 1561.963 | 86 | air |  |
| 19 | sphere | infinity | -264.6314 | mirror | flat mirror, drawn straight |
| 20 | sphere | 127.362 | -20 | CaF2 |  |
| 21 | sphere | 702.6119 | -31.1397 | air |  |
| 22 | even asphere | 164.9999 | -27 | CaF2 |  |
| 23 | sphere | 422.8572 | -43.0899 | air |  |
| 24 | sphere | 196.5261 | 43.0899 | mirror | concave mirror |
| 25 | sphere | 422.8572 | 27 | CaF2 |  |
| 26 | even asphere | 164.9999 | 31.1397 | air |  |
| 27 | sphere | 702.6119 | 20 | CaF2 |  |
| 28 | sphere | 127.362 | 264.6314 | air |  |
| 29 | sphere | infinity | -85 | mirror | flat mirror, drawn straight |
| 30 | sphere | 2164.9673 | -24.7566 | CaF2 |  |
| 31 | sphere | 219.1763 | -1 | air |  |
| 32 | sphere | -296.9471 | -26.3606 | CaF2 |  |
| 33 | sphere | 1129.3092 | -20.0736 | air |  |
| 34 | sphere | -243.2548 | -28.2049 | CaF2 |  |
| 35 | sphere | -1226.1325 | -37.0789 | air |  |
| 36 | even asphere | 249.2995 | -18 | CaF2 |  |
| 37 | sphere | -367.2759 | -192.0672 | air |  |
| 38 | even asphere | 800 | -28.4116 | CaF2 |  |
| 39 | sphere | 247.6103 | -30.2659 | air |  |
| 40 | sphere | -246.9554 | -33.9672 | CaF2 |  |
| 41 | even asphere | -1000 | -20.9789 | air |  |
| 42 | sphere | infinity | -5 | air | stop |
| 43 | sphere | -420.5483 | -47.2146 | CaF2 |  |
| 44 | sphere | 412.3925 | -21.7678 | air |  |
| 45 | sphere | 197.9152 | -25 | CaF2 |  |
| 46 | sphere | 280.633 | -1 | air |  |
| 47 | sphere | infinity | -27.1468 | CaF2 |  |
| 48 | sphere | 531.5277 | -1 | air |  |
| 49 | sphere | -422.7241 | -30.363 | CaF2 |  |
| 50 | sphere | 3025 | -1 | air |  |
| 51 | sphere | -191.037 | -31.1678 | CaF2 |  |
| 52 | even asphere | -674.8686 | -1 | air |  |
| 53 | sphere | -128.0047 | -34.6343 | CaF2 |  |
| 54 | sphere | -583.8584 | -7.3608 | air |  |
| 55 | sphere | -681.9357 | -18 | CaF2 |  |
| 56 | sphere | infinity | -20 | air |  |
| 57 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.5593067. A mirror sends the light back into the material
in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -8.56936E-08 | 2.46201E-12 | -1.55668E-16 | 9.43386E-21 | -6.07941E-25 | 2.17159E-29 |
| 8 | 0 | -1.69055E-07 | 2.05649E-12 | 2.6374E-15 | -1.76419E-19 | -5.01834E-24 | 9.35851E-28 |
| 18 | 0 | 1.24311E-08 | -6.4284E-14 | 3.52871E-18 | -1.74809E-22 | 3.51815E-26 | -3.53925E-30 |
| 22 | 0 | -2.43802E-08 | -8.60903E-13 | -1.80247E-17 | -2.47315E-22 | -6.90946E-29 | -1.56721E-31 |
| 26 | 0 | -2.43802E-08 | -8.60903E-13 | -1.80247E-17 | -2.47315E-22 | -6.90946E-29 | -1.56721E-31 |
| 36 | 0 | -5.26088E-09 | 8.00291E-13 | -2.02514E-16 | 1.45524E-20 | -5.76378E-25 | -1.52735E-31 |
| 38 | 0 | 3.20217E-08 | 4.27793E-13 | -1.75553E-17 | 8.55718E-22 | -2.67846E-26 | 4.75297E-31 |
| 41 | 0 | -1.46322E-08 | 6.43322E-14 | -2.51761E-17 | 1.37244E-21 | -2.75604E-26 | 3.93456E-31 |
| 52 | 0 | -3.13761E-08 | -8.78276E-13 | 9.23919E-17 | -1.30689E-20 | 7.70494E-25 | -2.28846E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.84 |  | 0.0084 | printed | text |
| image | paraxial image behind the last surface of the table |  | -20 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of calcium fluoride (fluorite) is 1.5593067 at 157.6244 nm.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.84 at the image is printed. The one at the object is this times
  the magnification.
- Field: the radius of the image circle is printed. The field is a slit of 22 x 5 mm, 3 mm beside
  the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
