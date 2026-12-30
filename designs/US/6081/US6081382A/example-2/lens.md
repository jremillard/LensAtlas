# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.8

- lens: US6081382A/example-2
- source: US6081382A
- example: Working example 2, Tables 2A and 2B, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. A beam splitter sends the
light to a concave mirror. It comes back through the beam splitter and is turned by a flat mirror
into the last group of lenses. All lenses are of fused silica, some surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.56033.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 45.779 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.12.
- Image: surface 54, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -334.1305 | 48.066 | SiO2 |  |
| 2 | sphere | 725.6366 | 50.024 | air |  |
| 3 | sphere | 418.387 | 38.81 | SiO2 |  |
| 4 | sphere | 1086.6168 | 44.046 | air |  |
| 5 | sphere | -150.8403 | 27.176 | SiO2 |  |
| 6 | sphere | -230.4165 | 1.505 | air |  |
| 7 | sphere | -928.0353 | 29.029 | SiO2 |  |
| 8 | sphere | -315.2488 | 1.088 | air |  |
| 9 | sphere | -7635.0848 | 30.35 | SiO2 |  |
| 10 | sphere | -464.3986 | 0.5 | air |  |
| 11 | sphere | 1401.6433 | 32.18 | SiO2 |  |
| 12 | sphere | -643.1938 | 70.652 | air |  |
| 13 | sphere | infinity | 85 | SiO2 |  |
| 14 | sphere | infinity | -85 | mirror | flat mirror, drawn straight |
| 15 | sphere | infinity | -1 | air |  |
| 16 | sphere | infinity | -8 | SiO2 |  |
| 17 | sphere | infinity | -0.5 | air |  |
| 18 | sphere | -4072.6632 | -20 | SiO2 |  |
| 19 | even asphere | -346.9845 | -29.749 | air |  |
| 20 | sphere | 694.6245 | 29.749 | mirror | concave mirror |
| 21 | even asphere | -346.9845 | 20 | SiO2 |  |
| 22 | sphere | -4072.6632 | 0.5 | air |  |
| 23 | sphere | infinity | 8 | SiO2 |  |
| 24 | sphere | infinity | 1 | air |  |
| 25 | sphere | infinity | 85 | SiO2 |  |
| 26 | sphere | infinity | 85 | SiO2 |  |
| 27 | sphere | infinity | 1 | air |  |
| 28 | sphere | infinity | 8 | SiO2 |  |
| 29 | sphere | infinity | 0.5 | air |  |
| 30 | sphere | 1777.8289 | 20.015 | SiO2 |  |
| 31 | sphere | 227.6422 | 180 | air |  |
| 32 | sphere | infinity | -140 | mirror | flat mirror, drawn straight |
| 33 | even asphere | -512.9805 | -36.668 | SiO2 |  |
| 34 | sphere | 1543.4659 | -5 | air |  |
| 35 | sphere | infinity | -8.025 | air | stop |
| 36 | sphere | -438.3116 | -44.882 | SiO2 |  |
| 37 | sphere | -8385.5474 | -12.948 | air |  |
| 38 | sphere | -336.3081 | -35.261 | SiO2 |  |
| 39 | sphere | -1238.6529 | -54.431 | air |  |
| 40 | sphere | 315.8425 | -28 | SiO2 |  |
| 41 | sphere | 430 | -0.5 | air |  |
| 42 | sphere | infinity | -25.77 | SiO2 |  |
| 43 | sphere | 585.7079 | -0.5 | air |  |
| 44 | sphere | -942.8948 | -30 | SiO2 |  |
| 45 | sphere | 2032.4766 | -0.5 | air |  |
| 46 | sphere | -201.22 | -25.729 | SiO2 |  |
| 47 | sphere | -367.18 | -1 | air |  |
| 48 | sphere | -127.6266 | -30.529 | SiO2 |  |
| 49 | sphere | -253.4279 | -14.686 | air |  |
| 50 | sphere | -696.3401 | -15 | SiO2 |  |
| 51 | sphere | -86.3431 | -3.483 | air |  |
| 52 | sphere | -92.4548 | -53 | SiO2 |  |
| 53 | sphere | -4239.8801 | -11.6 | air |  |
| 54 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 1.14032 | 6.40687E-09 | 1.32104E-14 | 3.53193E-19 | -5.56927E-24 |
| 21 | 1.14032 | 6.40687E-09 | 1.32104E-14 | 3.53193E-19 | -5.56927E-24 |
| 33 | -2.69288 | 3.84944E-09 | 1.08895E-14 | 1.14774E-21 | -3.05554E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | -11.6 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the conic constant of surface 33 is printed as 2.69288. With that the edge of the beam
  is hundreds of wavelengths off. With -2.69288 the path difference is a third of a wavelength.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: half the diagonal of the slit on the wafer, 25 mm x 8 mm, with its middle on the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.4 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
