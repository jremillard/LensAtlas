# Lithography lens with a concave mirror and an off-axis slit for 193 nm, NA 0.77

- lens: US6097537A/example-3
- source: US6097537A
- example: Working example 3, Tables 3A and 3B, in text.md
- type: lithography, mirrors and lenses
- elements: 23
- surfaces: sphere, even asphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.77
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

- Object at a distance of 125.1 from surface 1.
- Stop: surface 53.
- Numerical aperture at the object 0.1925.
- Field: object heights up to 66.8.
- Image: surface 66, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -110 | mirror | flat mirror, drawn straight |
| 2 | sphere | -1788.71693 | -33 | SiO2 |  |
| 3 | sphere | 419.30758 | -0.0972 | air |  |
| 4 | sphere | -250.51272 | -40 | SiO2 |  |
| 5 | sphere | -2095.38285 | -132.582944 | air |  |
| 6 | sphere | 280.08897 | -27 | SiO2 |  |
| 7 | sphere | 286.06919 | -0.1 | air |  |
| 8 | sphere | -2344.69801 | -25 | SiO2 |  |
| 9 | sphere | -139.16277 | -10.583805 | air |  |
| 10 | sphere | -230.81019 | -45 | SiO2 |  |
| 11 | sphere | 289.72574 | -0.1 | air |  |
| 12 | sphere | 396.50913 | -17 | SiO2 |  |
| 13 | sphere | -202.10491 | -2.545072 | air |  |
| 14 | sphere | -245.66623 | -25 | SiO2 |  |
| 15 | sphere | -850.43638 | -18.6 | air |  |
| 16 | sphere | 191.90096 | -17 | SiO2 |  |
| 17 | sphere | 1441.97113 | -8.542734 | air |  |
| 18 | sphere | -319.52135 | -25 | SiO2 |  |
| 19 | sphere | -1032.91485 | -35.03785 | air |  |
| 20 | sphere | 229.55442 | -18 | SiO2 |  |
| 21 | sphere | 391.22655 | -20.529633 | air |  |
| 22 | sphere | 293.81625 | 20.529633 | mirror | concave mirror |
| 23 | sphere | 391.22655 | 18 | SiO2 |  |
| 24 | sphere | 229.55442 | 35.03785 | air |  |
| 25 | sphere | -1032.91485 | 25 | SiO2 |  |
| 26 | sphere | -319.52135 | 8.542734 | air |  |
| 27 | sphere | 1441.97113 | 17 | SiO2 |  |
| 28 | sphere | 191.90096 | 18.6 | air |  |
| 29 | sphere | -850.43638 | 25 | SiO2 |  |
| 30 | sphere | -245.66623 | 2.545072 | air |  |
| 31 | sphere | -202.10491 | 17 | SiO2 |  |
| 32 | sphere | 396.50913 | 0.1 | air |  |
| 33 | sphere | 289.72574 | 45 | SiO2 |  |
| 34 | sphere | -230.81019 | 10.583805 | air |  |
| 35 | sphere | -139.16277 | 25 | SiO2 |  |
| 36 | sphere | -2344.69801 | 0.1 | air |  |
| 37 | sphere | 286.06919 | 27 | SiO2 |  |
| 38 | sphere | 280.08897 | 132.582944 | air |  |
| 39 | sphere | -2095.38285 | 40 | SiO2 |  |
| 40 | sphere | -250.51272 | 0.0972 | air |  |
| 41 | sphere | 419.30758 | 33 | SiO2 |  |
| 42 | sphere | -1788.71639 | 347.180778 | air |  |
| 43 | even asphere | 1555.13047 | 40 | SiO2 |  |
| 44 | sphere | -360.06064 | 118.910547 | air |  |
| 45 | sphere | -397.98234 | 21 | SiO2 |  |
| 46 | sphere | 301.1671 | 6.265312 | air |  |
| 47 | sphere | 456.49362 | 45 | SiO2 |  |
| 48 | sphere | -457.50529 | 216.938305 | air |  |
| 49 | sphere | -912.13011 | 24 | SiO2 |  |
| 50 | sphere | 285.72541 | 2.77946 | air |  |
| 51 | sphere | 324.54787 | 56 | SiO2 |  |
| 52 | sphere | -517.93077 | 33.030511 | air |  |
| 53 | sphere | infinity | 10 | air |  |
| 54 | sphere | 232.91811 | 25 | SiO2 |  |
| 55 | even asphere | 247.47594 | 13.513156 | air |  |
| 56 | sphere | 272.86464 | 45 | SiO2 |  |
| 57 | sphere | -1299.32741 | 13.009095 | air |  |
| 58 | sphere | 181.50497 | 55 | SiO2 |  |
| 59 | sphere | 3103.88212 | 57.514255 | air |  |
| 60 | sphere | 122.5958 | 33 | SiO2 |  |
| 61 | sphere | 842.87047 | 6.90683 | air |  |
| 62 | sphere | 2024.08428 | 12 | SiO2 |  |
| 63 | sphere | 171.55062 | 0.1 | air |  |
| 64 | sphere | 121.1296 | 45 | SiO2 |  |
| 65 | sphere | 1872.51465 | 6 | air |  |
| 66 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 43 | 0 | -5.64743E-09 | 3.01731E-15 | -4.87516E-19 | -2.57273E-23 |
| 55 | 0 | 1.91005E-08 | 1.83987E-13 | 2.11392E-18 | 2.9749E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.77 |  | 0.0077 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The glass behind surface 31 is missing in the text. Fused silica is taken, as on the way there.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.77 at the image is printed. The one at the object is this times
  the magnification.
- Field: H is printed. The slit on the wafer is 25 mm x 6.6 mm, outside the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
