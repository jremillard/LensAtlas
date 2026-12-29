# Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.7

- lens: US6097537A/example-4
- source: US6097537A
- example: Working example 4, Tables 4A and 4B, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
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

- Object at a distance of 160.1 from surface 1.
- Stop: surface 45.
- Numerical aperture at the object 0.175.
- Field: object heights up to 70.36.
- Image: surface 58, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -10 | mirror | flat mirror, drawn straight |
| 2 | sphere | -1788.71639 | -29 | SiO2 |  |
| 3 | sphere | 419.30758 | -0.0972 | air |  |
| 4 | sphere | -250.61403 | -33 | SiO2 |  |
| 5 | sphere | -6136.00339 | -138.422781 | air |  |
| 6 | sphere | 244.13129 | -27 | SiO2 |  |
| 7 | sphere | 236.86664 | -0.2 | air |  |
| 8 | sphere | -441.03076 | -17 | SiO2 |  |
| 9 | sphere | -130.33902 | -13.232045 | air |  |
| 10 | sphere | -391.22278 | -19 | SiO2 |  |
| 11 | sphere | -4917.23961 | -18.6 | air |  |
| 12 | sphere | 245.26287 | -17 | SiO2 |  |
| 13 | sphere | -1615.89591 | -1.84345 | air |  |
| 14 | sphere | -241.9587 | -25 | SiO2 |  |
| 15 | sphere | 14452.00549 | -62.163582 | air |  |
| 16 | sphere | 145.04293 | -18 | SiO2 |  |
| 17 | sphere | 347.29355 | -19.661891 | air |  |
| 18 | sphere | 248.23614 | 19.661891 | mirror | concave mirror |
| 19 | sphere | 347.29355 | 18 | SiO2 |  |
| 20 | sphere | 145.04293 | 62.163582 | air |  |
| 21 | sphere | 14452.00549 | 25 | SiO2 |  |
| 22 | sphere | -241.9587 | 1.84345 | air |  |
| 23 | sphere | -1615.89591 | 17 | SiO2 |  |
| 24 | sphere | 245.26287 | 18.6 | air |  |
| 25 | sphere | -4917.23957 | 19 | SiO2 |  |
| 26 | sphere | -391.22278 | 13.232045 | air |  |
| 27 | sphere | -130.33902 | 17 | SiO2 |  |
| 28 | sphere | -441.03076 | 0.2 | air |  |
| 29 | sphere | 236.86664 | 27 | SiO2 |  |
| 30 | sphere | 244.13129 | 138.422781 | air |  |
| 31 | sphere | -6136.00339 | 33 | SiO2 |  |
| 32 | sphere | -250.61403 | 0.0972 | air |  |
| 33 | sphere | 419.30758 | 29 | SiO2 |  |
| 34 | sphere | -1788.71639 | 291.668555 | air |  |
| 35 | even asphere | 8637.19547 | 32 | SiO2 |  |
| 36 | sphere | -278.32248 | 120.501173 | air |  |
| 37 | sphere | -284.21267 | 21 | SiO2 |  |
| 38 | sphere | 380 | 7.64033 | air |  |
| 39 | sphere | 977.55302 | 45 | SiO2 |  |
| 40 | sphere | -289.72006 | 188.67429 | air |  |
| 41 | sphere | -782.07989 | 24 | SiO2 |  |
| 42 | sphere | 275 | 2.199165 | air |  |
| 43 | sphere | 311.81819 | 56 | SiO2 |  |
| 44 | sphere | -375.13741 | 11.58872 | air |  |
| 45 | sphere | infinity | 10 | air |  |
| 46 | sphere | 196.65458 | 25 | SiO2 |  |
| 47 | even asphere | 180.51391 | 10.087193 | air |  |
| 48 | sphere | 253.87648 | 40 | SiO2 |  |
| 49 | sphere | 8600.70931 | 2.214198 | air |  |
| 50 | sphere | 157.11074 | 48 | SiO2 |  |
| 51 | sphere | 1256.41165 | 55.106219 | air |  |
| 52 | sphere | 113.93043 | 33 | SiO2 |  |
| 53 | sphere | 886.99217 | 8.485632 | air |  |
| 54 | sphere | -18818.69933 | 12 | SiO2 |  |
| 55 | sphere | 207.40711 | 0.1 | air |  |
| 56 | sphere | 109.31199 | 45 | SiO2 |  |
| 57 | sphere | 14193.19706 | 6 | air |  |
| 58 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 35 | 0 | -1.2369E-08 | 1.29803E-14 | -2.12874E-19 | -9.43396E-23 |
| 47 | 0 | 1.36582E-08 | 1.93143E-13 | 3.06903E-18 | 4.87055E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Field: H is printed. The slit on the wafer is 25 mm x 6.6 mm, outside the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
