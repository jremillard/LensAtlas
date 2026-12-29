# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.65

- lens: US6081382A/example-1
- source: US6081382A
- example: Working example 1, Tables 1A and 1B, in text.md
- type: lithography, mirrors and lenses
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. A beam splitter sends the
light to a concave mirror. It comes back through the beam splitter and is turned by a flat mirror
into the last group of lenses. Lenses of fused silica and calcium fluoride, some surfaces are
aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.56033 and CaF2 1.50146.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 57.331 from surface 1.
- Stop: surface 29.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.12.
- Image: surface 44, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -153.1541 | 23.661 | SiO2 |  |
| 2 | sphere | -230.8002 | 0.5 | air |  |
| 3 | sphere | 235.6958 | 15 | SiO2 |  |
| 4 | even asphere | 210 | 96.454 | air |  |
| 5 | sphere | -124.5527 | 15.014 | SiO2 |  |
| 6 | sphere | -223.1037 | 2.735 | air |  |
| 7 | sphere | -1189.4584 | 29.677 | SiO2 |  |
| 8 | sphere | -231.4485 | 3.773 | air |  |
| 9 | sphere | 1693.4491 | 25.538 | SiO2 |  |
| 10 | sphere | -482.0075 | 6.363 | air |  |
| 11 | sphere | 449.2508 | 24.083 | SiO2 |  |
| 12 | sphere | -5305.8747 | 70 | air |  |
| 13 | sphere | infinity | 65 | SiO2 |  |
| 14 | sphere | infinity | -65 | mirror | flat mirror, drawn straight |
| 15 | sphere | infinity | -6.748 | air |  |
| 16 | sphere | 710.0054 | -15 | SiO2 |  |
| 17 | sphere | -371.7333 | -20.039 | air |  |
| 18 | sphere | 516.7041 | 20.039 | mirror | concave mirror |
| 19 | sphere | -371.7333 | 15 | SiO2 |  |
| 20 | sphere | 710.0054 | 6.748 | air |  |
| 21 | sphere | infinity | 65 | SiO2 |  |
| 22 | sphere | infinity | 65 | SiO2 |  |
| 23 | sphere | infinity | 0.5 | air |  |
| 24 | sphere | 332.3467 | 15.306 | SiO2 |  |
| 25 | sphere | 168.1156 | 130 | air |  |
| 26 | sphere | infinity | -100 | mirror | flat mirror, drawn straight |
| 27 | even asphere | -443.0711 | -23.168 | SiO2 |  |
| 28 | sphere | 733.1198 | -10 | air |  |
| 29 | sphere | infinity | -10 | air | stop |
| 30 | sphere | -286.7891 | -25.014 | CaF2 |  |
| 31 | sphere | 7561.5538 | -10.137 | air |  |
| 32 | sphere | 492.8999 | -25 | SiO2 |  |
| 33 | sphere | 1269.2772 | -58.855 | air |  |
| 34 | sphere | -1033.9777 | -25 | SiO2 |  |
| 35 | sphere | 432.9074 | -0.5 | air |  |
| 36 | sphere | -229.562 | -26.638 | SiO2 |  |
| 37 | sphere | 2047.5408 | -0.5 | air |  |
| 38 | sphere | -127.6925 | -24.732 | CaF2 |  |
| 39 | sphere | -419.1295 | -9.601 | air |  |
| 40 | sphere | 833.6161 | -36.247 | SiO2 |  |
| 41 | sphere | 973.7202 | -0.5 | air |  |
| 42 | sphere | -1242.0973 | -56 | SiO2 |  |
| 43 | sphere | 23719.9498 | -12 | air |  |
| 44 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033; CaF2 is calcium fluoride with the index 1.50146. A
mirror sends the light back into the material in front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.21495E-08 | 9.73748E-13 | -4.86853E-17 | 1.34711E-21 |
| 27 | 0 | 1.39028E-08 | 1.39351E-13 | 2.09333E-18 | 1.65121E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.65 |  | 0.0065 | printed | text |
| image | paraxial image behind the last surface of the table |  | -12 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.65 at the image is printed. The one at the object is this times
  the magnification.
- Field: half the diagonal of the slit on the wafer, 25 mm x 8 mm, with its middle on the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
