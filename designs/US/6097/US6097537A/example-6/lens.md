# Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.8

- lens: US6097537A/example-6
- source: US6097537A
- example: Working example 6, Tables 6A and 6B, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, even asphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.193
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light passes a group of
lenses twice, there and back from a concave mirror, and makes an image beside the axis. A second
group, with the stop inside, focuses it on the wafer. Lenses of fused silica and calcium fluoride,
two aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.56033.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 176.024677 from surface 1.
- Stop: surface 53.
- Numerical aperture at the object 0.2.
- Field: object heights up to 70.36.
- Image: surface 66, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -20 | mirror | flat mirror, drawn straight |
| 2 | sphere | -1788.71639 | -33 | SiO2 |  |
| 3 | sphere | 419.30758 | -0.0972 | air |  |
| 4 | sphere | -268.74569 | -40 | SiO2 |  |
| 5 | sphere | -3732.51475 | -132.767922 | air |  |
| 6 | sphere | 239.37693 | -27 | SiO2 |  |
| 7 | sphere | 244.82836 | -0.216094 | air |  |
| 8 | sphere | -2548.31604 | -25 | SiO2 |  |
| 9 | sphere | -143.32698 | -8.449526 | air |  |
| 10 | sphere | -204.9039 | -45 | SiO2 |  |
| 11 | sphere | 272.57153 | -0.1 | air |  |
| 12 | sphere | 327.21563 | -17 | SiO2 |  |
| 13 | sphere | -181.11096 | -5.57146 | air |  |
| 14 | sphere | -266.20425 | -25 | SiO2 |  |
| 15 | sphere | -1015.69653 | -18.6 | air |  |
| 16 | sphere | 194.20523 | -17 | SiO2 |  |
| 17 | sphere | 997.00876 | -6.595016 | air |  |
| 18 | sphere | -338.50796 | -25 | SiO2 |  |
| 19 | sphere | -3625.68572 | -29.822032 | air |  |
| 20 | sphere | 222.83295 | -18 | SiO2 |  |
| 21 | sphere | 455.8152 | -42.796334 | air |  |
| 22 | sphere | 295.5043 | 42.796334 | mirror | concave mirror |
| 23 | sphere | 455.8152 | 18 | SiO2 |  |
| 24 | sphere | 222.83295 | 29.822032 | air |  |
| 25 | sphere | -3625.68572 | 25 | SiO2 |  |
| 26 | sphere | -338.50796 | 6.595016 | air |  |
| 27 | sphere | 997.00876 | 17 | SiO2 |  |
| 28 | sphere | 194.20523 | 18.6 | air |  |
| 29 | sphere | -1015.69652 | 25 | SiO2 |  |
| 30 | sphere | -266.20425 | 5.57146 | air |  |
| 31 | sphere | -181.11096 | 17 | SiO2 |  |
| 32 | sphere | 327.21563 | 0.1 | air |  |
| 33 | sphere | 272.57153 | 45 | SiO2 |  |
| 34 | sphere | -204.9039 | 8.449526 | air |  |
| 35 | sphere | -143.32698 | 25 | SiO2 |  |
| 36 | sphere | -2548.31604 | 0.216094 | air |  |
| 37 | sphere | 244.82836 | 27 | SiO2 |  |
| 38 | sphere | 239.37693 | 132.767922 | air |  |
| 39 | sphere | -3732.51475 | 40 | SiO2 |  |
| 40 | sphere | -268.74569 | 0.0972 | air |  |
| 41 | sphere | 419.30758 | 33 | SiO2 |  |
| 42 | sphere | -1788.71639 | 322.860627 | air |  |
| 43 | even asphere | 1988.1396 | 40 | SiO2 |  |
| 44 | sphere | -346.17707 | 118.096619 | air |  |
| 45 | sphere | -314.01518 | 21 | SiO2 |  |
| 46 | sphere | 380 | 7.483728 | air |  |
| 47 | sphere | 692.44628 | 45 | SiO2 |  |
| 48 | sphere | -337.77571 | 215.9891 | air |  |
| 49 | sphere | -792.05453 | 24 | SiO2 |  |
| 50 | sphere | 285.31369 | 2.593128 | air |  |
| 51 | sphere | 316.36067 | 56 | SiO2 |  |
| 52 | sphere | -463.77046 | 38.289875 | air |  |
| 53 | sphere | infinity | 11.964033 | air |  |
| 54 | sphere | 233.30662 | 25 | SiO2 |  |
| 55 | even asphere | 234.22897 | 13.010023 | air |  |
| 56 | sphere | 255.5255 | 45 | SiO2 |  |
| 57 | sphere | -2621.18382 | 12.423981 | air |  |
| 58 | sphere | 181.15092 | 55 | SiO2 |  |
| 59 | sphere | 3385.66441 | 57.958719 | air |  |
| 60 | sphere | 120.2435 | 33 | SiO2 |  |
| 61 | sphere | 683.24154 | 5.786488 | air |  |
| 62 | sphere | 1209.7834 | 12 | SiO2 |  |
| 63 | sphere | 174.98798 | 0.101872 | air |  |
| 64 | sphere | 125.78514 | 45 | SiO2 |  |
| 65 | sphere | 1885.85548 | 6 | air |  |
| 66 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 43 | 0 | -6.19385E-09 | 1.20817E-14 | -1.9742E-19 | -2.95727E-23 |
| 55 | 0 | 1.74263E-08 | 2.04171E-13 | 2.68111E-18 | 4.77853E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 11 is printed as -272.57153 and works only as 272.57153. The
  radius of surface 36 is printed as -2458.31604. On the way there the same surface has 2548.31604,
  and that is right.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: H is printed. The slit on the wafer is 25 mm x 6.6 mm, outside the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
