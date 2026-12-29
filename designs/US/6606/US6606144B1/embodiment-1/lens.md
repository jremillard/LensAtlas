# Lithography lens for 157 nm, 1:4, NA 0.75, with six aspheres

- lens: US6606144B1/embodiment-1
- source: US6606144B1
- example: First Embodiment, table 1 in text.md
- type: lithography, lenses
- elements: 19
- surfaces: sphere, even asphere
- materials: calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.15762
- reading: AI

## Description

A lens for step-and-scan machines with a fluorine laser of 157 nm, by Nikon. It makes the picture of
the mask four times smaller on the wafer. All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at the wavelength of the laser, 157.62 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 40.6446 from surface 1.
- Stop: surface 25.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 11.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -446.6132 | 12 | CaF2 | asphere |
| 2 | 554.7232 | 22.58 | air |  |
| 3 | -92.3259 | 46.8618 | CaF2 |  |
| 4 | -6695.3973 | 1.1105 | air | asphere |
| 5 | 3832.993 | 50 | CaF2 |  |
| 6 | -179.0867 | 2.1599 | air |  |
| 7 | 552.3099 | 44.4615 | CaF2 |  |
| 8 | -337.8904 | 72.313 | air |  |
| 9 | 416.2197 | 34.5857 | CaF2 |  |
| 10 | -885.0528 | 1 | air |  |
| 11 | 179.8393 | 45.7388 | CaF2 | asphere |
| 12 | -3356.1983 | 59.3145 | air |  |
| 13 | -4096.8404 | 12 | CaF2 |  |
| 14 | 160.6568 | 14.5833 | air |  |
| 15 | -317.8664 | 12 | CaF2 |  |
| 16 | 146.7839 | 35.8889 | air |  |
| 17 | -96.9946 | 12.8163 | CaF2 |  |
| 18 | 190.5253 | 13.5021 | air | asphere |
| 19 | -335.6495 | 50 | CaF2 |  |
| 20 | -220.3094 | 1 | air |  |
| 21 | -2196.6594 | 26.1615 | CaF2 |  |
| 22 | -200.6039 | 62.7317 | air |  |
| 23 | 245 | 38.2977 | CaF2 |  |
| 24 | -522.029 | 1 | air |  |
| 25 | infinity | 17.3237 | air | stop |
| 26 | -268.672 | 20.2571 | CaF2 |  |
| 27 | 312.7719 | 6.2767 | air | asphere |
| 28 | 421.1502 | 30.5995 | CaF2 |  |
| 29 | -570.5232 | 1 | air |  |
| 30 | 392.6194 | 38.7693 | CaF2 |  |
| 31 | -392.6194 | 18.3534 | air |  |
| 32 | 208.4943 | 34.419 | CaF2 |  |
| 33 | 993.1946 | 13.7466 | air |  |
| 34 | 100.178 | 50 | CaF2 |  |
| 35 | 182.3029 | 1.4636 | air |  |
| 36 | 100.1446 | 20.5148 | CaF2 |  |
| 37 | 166.7499 | 6.9737 | air | asphere |
| 38 | 23871.5667 | 36.7374 | CaF2 |  |
| 39 | infinity | 10.8134 | air |  |

CaF2 is calcium fluoride with the index 1.5593067.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.9314E-07 | -8.24604E-12 | 2.9028E-16 | -1.63368E-20 | -7.4815E-24 | 1.91873E-27 |
| 4 | 0 | 4.89084E-08 | -2.20485E-12 | 9.62305E-17 | -2.87934E-21 | 3.18426E-26 | 7.36564E-31 |
| 11 | 0 | -3.50067E-09 | -2.54455E-13 | -4.64126E-18 | -3.07104E-22 | -2.47414E-28 | -4.75856E-31 |
| 18 | 0 | 1.03662E-07 | -1.41741E-11 | 4.95429E-16 | 5.67158E-20 | -6.55441E-24 | 2.27245E-28 |
| 27 | 0 | 1.66512E-08 | 5.72516E-14 | -9.31419E-18 | -1.4199E-22 | 3.47373E-27 | -3.57575E-32 |
| 37 | 0 | -8.273E-09 | -1.50446E-11 | -1.19559E-15 | -3.67677E-20 | 1.4036E-23 | 4.43761E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.25 |  | 0.001 | printed | head of the table |
| image | paraxial image behind the last surface |  | 10.8134 | mm | 0.05 | printed | WD, head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: a quarter of the printed 0.75 at the wafer.
- Field: half of the printed diameter of the image circle.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
