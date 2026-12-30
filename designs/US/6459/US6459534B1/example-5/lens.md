# Lithography lens for 193 nm, NA 0.65, example 5

- lens: US6459534B1/example-5
- source: US6459534B1
- example: Numerical example 5, in text.md
- type: lithography, lenses
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.1934
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Canon, from the patent
"Projection optical system and projection exposure apparatus with the same, and device manufacturing
method". All lenses are quartz glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 105.794 from surface 1.
- Stop: surface 21.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 17.882 | 1.56020 |  |
| 2 | -250.133 | 1 | air |  |
| 3 | 235.685 | 22.006 | 1.56020 | asphere |
| 4 | infinity | 68.311 | air |  |
| 5 | infinity | 10.923 | 1.56020 |  |
| 6 | 120 | 27.407 | air | asphere |
| 7 | -111.992 | 10.923 | 1.56020 |  |
| 8 | 191.182 | 70.036 | air |  |
| 9 | infinity | 35.22 | 1.56020 |  |
| 10 | -224.08 | 1 | air | asphere |
| 11 | 1399.483 | 39.072 | 1.56020 |  |
| 12 | -280 | 1 | air |  |
| 13 | 516.986 | 37.25 | 1.56020 |  |
| 14 | -450 | 1 | air |  |
| 15 | 147.904 | 33.785 | 1.56020 |  |
| 16 | 360.855 | 41.649 | air |  |
| 17 | infinity | 10.923 | 1.56020 |  |
| 18 | 105.311 | 37.856 | air | asphere |
| 19 | -169.528 | 10.923 | 1.56020 |  |
| 20 | 149.323 | 65.245 | air |  |
| 21 | infinity | 23.307 | air | stop |
| 22 | infinity | 29.615 | 1.56020 |  |
| 23 | -238.014 | 1 | air | asphere |
| 24 | 313.704 | 47.368 | 1.56020 |  |
| 25 | -499.327 | 65.792 | air |  |
| 26 | 288.517 | 27.03 | 1.56020 | asphere |
| 27 | infinity | 4.645 | air |  |
| 28 | 267.902 | 38.643 | 1.56020 |  |
| 29 | -681.522 | 1 | air |  |
| 30 | 128.019 | 33.307 | 1.56020 |  |
| 31 | 155.605 | 79.088 | air |  |

The number in the material column is the index at 193.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.578734E-08 | 4.745639E-13 | 6.50068E-17 | -1.678018E-20 | 4.279562E-24 | -5.17601E-28 | 2.484636E-32 |
| 6 | 0 | -9.012676E-09 | -4.358875E-12 | -5.57757E-17 | -3.179812E-19 | 1.580398E-22 | -3.918078E-26 | 3.088655E-30 |
| 10 | 0 | -5.919258E-09 | 2.008735E-13 | -6.096359E-18 | 1.940507E-23 | 1.047034E-26 | -7.575362E-31 | 4.928976E-35 |
| 18 | 0 | 2.35192E-08 | -4.671977E-12 | -4.175338E-16 | 2.375526E-20 | -2.516616E-23 | 3.803074E-27 | -3.735821E-31 |
| 23 | 0 | 1.493638E-08 | 3.57029E-14 | 9.485448E-18 | -1.321261E-22 | 1.677141E-26 | -8.093104E-31 | -2.980126E-36 |
| 26 | 0 | -9.318603E-09 | -1.123034E-12 | 1.185523E-17 | -8.210662E-22 | 3.624204E-26 | -1.39816E-30 | 1.728304E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Misprint: one term of an aspheric surface is printed as -6096359e-018. -6.096359e-018 is used. The
  decimal point is lost.
- Misprint: one term of an aspheric surface is printed as -8.210662e-002. -8.210662e-022 is used.
- Field: the image field has a diameter of 27.3 mm.
- Last thickness: from the printed distance of 1000 mm between mask and wafer.
- With this correction the path difference on the axis at NA 0.65 is 0.032 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
