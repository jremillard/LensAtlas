# Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres

- lens: US6606144B1/embodiment-2
- source: US6606144B1
- example: Second Embodiment, table 2 in text.md
- type: lithography, lenses
- elements: 19
- surfaces: sphere, even asphere
- materials: calcium fluoride and fused silica, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.193306
- reading: AI

## Description

A lens for step-and-scan machines with an argon fluoride laser of 193 nm, by Nikon. It makes the
picture of the mask four times smaller on the wafer. The lenses are of fused silica and a few of
calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at the wavelength of the laser, 193.306 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 50.2691 from surface 1.
- Stop: surface 25.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -310.0151 | 14.1998 | SiO2 |  |
| 2 | 303.6996 | 31.5711 | air | asphere |
| 3 | -100.7999 | 43.9802 | SiO2 |  |
| 4 | -223.9596 | 9.5226 | air | asphere |
| 5 | 723.6127 | 40.8525 | SiO2 |  |
| 6 | -326.4452 | 1.4173 | air | asphere |
| 7 | 1771.0971 | 46.9449 | SiO2 |  |
| 8 | -289.4624 | 104.4363 | air |  |
| 9 | 315.8237 | 54.1717 | SiO2 |  |
| 10 | -982.0234 | 5.9069 | air |  |
| 11 | 177.1899 | 46.2445 | CaF2 |  |
| 12 | 2145.8394 | 52.0242 | air |  |
| 13 | -383.7553 | 14.4116 | SiO2 |  |
| 14 | 103.2214 | 24.7417 | air |  |
| 15 | -406.0024 | 33.8665 | SiO2 |  |
| 16 | 264.303 | 20.2564 | air |  |
| 17 | -130.6551 | 36.7937 | SiO2 | asphere |
| 18 | 243.2466 | 22.7571 | air |  |
| 19 | -214.9802 | 30.3809 | SiO2 |  |
| 20 | -138.6461 | 1.672 | air |  |
| 21 | infinity | 21.7611 | SiO2 |  |
| 22 | -503.4971 | 3.2133 | air |  |
| 23 | 300 | 39.0994 | SiO2 |  |
| 24 | 1276.4893 | 64.3575 | air |  |
| 25 | infinity | 17.6348 | air | stop |
| 26 | 634.9754 | 23.4375 | SiO2 |  |
| 27 | 428.5036 | 1 | air | asphere |
| 28 | 374.4189 | 48.215 | CaF2 |  |
| 29 | -377.284 | 5.8246 | air |  |
| 30 | 312.6914 | 30.9155 | SiO2 |  |
| 31 | 1319.1903 | 24.0395 | air |  |
| 32 | 272.3437 | 35.8174 | SiO2 |  |
| 33 | 2421.5392 | 21.5533 | air |  |
| 34 | 111.2389 | 35.3044 | SiO2 |  |
| 35 | 217.9576 | 8.7809 | air |  |
| 36 | 117.8762 | 24.0827 | SiO2 |  |
| 37 | 206.3743 | 8.3992 | air | asphere |
| 38 | -4906.7588 | 47.4235 | SiO2 |  |
| 39 | infinity | 12.7196 | air |  |

CaF2 is calcium fluoride with the index 1.5014548; SiO2 is fused silica with the index 1.5603261.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.40916E-07 | 5.65597E-12 | -3.01261E-16 | -2.07339E-20 | 5.54668E-24 | -5.85529E-28 |
| 4 | 0 | 3.195E-09 | -6.16429E-13 | -1.70315E-17 | 4.86911E-21 | -1.44218E-25 | 9.26412E-30 |
| 6 | 0 | 2.63695E-08 | 6.76253E-13 | -8.28213E-18 | -1.21949E-21 | 5.72412E-26 | -8.06708E-31 |
| 17 | 0 | -8.79103E-08 | 9.50068E-13 | 1.84679E-16 | 1.97968E-20 | 1.07088E-24 | -1.73148E-28 |
| 27 | 0 | 4.01293E-09 | 3.00603E-13 | -3.1013E-18 | 2.69304E-23 | -1.08809E-28 | 3.41338E-33 |
| 37 | 0 | -1.4122E-08 | -7.60266E-12 | -4.29061E-16 | 1.79175E-21 | 7.05845E-24 | -3.21978E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.25 |  | 0.001 | printed | head of the table |
| image | paraxial image behind the last surface |  | 12.7196 | mm | 0.05 | printed | WD, head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: a quarter of the printed 0.75 at the wafer.
- Field: half of the printed diameter of the image circle.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
