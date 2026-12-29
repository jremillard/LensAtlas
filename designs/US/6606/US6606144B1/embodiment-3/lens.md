# Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres

- lens: US6606144B1/embodiment-3
- source: US6606144B1
- example: Third Embodiment, table 4 in text.md
- type: lithography, lenses
- elements: 20
- surfaces: sphere, even asphere
- materials: fused silica, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.193306
- reading: AI

## Description

A lens for step-and-scan machines with an argon fluoride laser of 193 nm, by Nikon. It makes the
picture of the mask four times smaller on the wafer. All lenses are of fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at the wavelength of the laser, 193.3 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 55.000001 from surface 1.
- Stop: surface 27.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7091.42905 | 15 | SiO2 | asphere |
| 2 | 355.28402 | 26.433708 | air |  |
| 3 | -130.38826 | 25.91881 | SiO2 |  |
| 4 | -754.549 | 17.524438 | air | asphere |
| 5 | -184.75652 | 50 | SiO2 |  |
| 6 | -201.31203 | 1 | air |  |
| 7 | -19890.02238 | 49.483069 | SiO2 |  |
| 8 | -316.51565 | 1 | air |  |
| 9 | 1245.95085 | 42.403865 | SiO2 |  |
| 10 | -498.42771 | 66.560407 | air |  |
| 11 | 278.47126 | 51.637906 | SiO2 |  |
| 12 | -5012.84861 | 1 | air |  |
| 13 | 289.66134 | 44.179422 | SiO2 | asphere |
| 14 | -2001.37857 | 42.267253 | air |  |
| 15 | 790.93523 | 49.069868 | SiO2 |  |
| 16 | 135.96684 | 33.309217 | air |  |
| 17 | -267.8784 | 17.040059 | SiO2 |  |
| 18 | 270.92888 | 19.267729 | air |  |
| 19 | -142.62085 | 16.121708 | SiO2 |  |
| 20 | 178.57511 | 16.822454 | air | asphere |
| 21 | -421.32209 | 50 | SiO2 |  |
| 22 | -259.46576 | 1 | air |  |
| 23 | -2487.25765 | 50 | SiO2 |  |
| 24 | -308.14629 | 76.76852 | air |  |
| 25 | 280 | 41.127434 | SiO2 |  |
| 26 | -720.48955 | 1 | air |  |
| 27 | infinity | 42.733304 | air | stop |
| 28 | -291.63339 | 24.106015 | SiO2 |  |
| 29 | 462.50054 | 3.91527 | air | asphere |
| 30 | 471.58425 | 40.504164 | SiO2 |  |
| 31 | -415.23032 | 1 | air |  |
| 32 | 454.04392 | 43.243602 | SiO2 |  |
| 33 | -454.04392 | 16.312093 | air |  |
| 34 | 165.07875 | 34.495142 | SiO2 |  |
| 35 | 339.14804 | 1 | air |  |
| 36 | 150 | 50 | SiO2 |  |
| 37 | 224.50669 | 1.70639 | air |  |
| 38 | 129.56425 | 36.373254 | SiO2 |  |
| 39 | 270.95319 | 6.298515 | air | asphere |
| 40 | -21804.34155 | 50 | SiO2 |  |
| 41 | infinity | 11.000007 | air |  |

SiO2 is fused silica with the index 1.560326.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.61814E-08 | -3.78122E-12 | 3.92716E-17 | 4.24498E-21 | -2.20614E-24 | 2.00305E-28 |
| 4 | 0 | 2.63695E-08 | -8.82693E-13 | 2.90428E-17 | 2.8545E-22 | -1.70241E-25 | 9.2923E-30 |
| 13 | 0 | -8.89053E-09 | -2.24185E-13 | -2.11101E-18 | -1.08571E-23 | 4.70441E-28 | 1.30782E-32 |
| 20 | 0 | 4.08033E-08 | -5.8285E-12 | 1.32297E-16 | 1.17896E-20 | -9.74397E-25 | 5.78268E-29 |
| 29 | 0 | 1.86307E-08 | -1.46992E-14 | -4.48096E-18 | -1.80733E-23 | 9.86636E-28 | -1.18893E-32 |
| 39 | 0 | -2.56013E-08 | -5.17336E-12 | 7.40082E-17 | -1.06082E-20 | 5.06294E-24 | -3.12361E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.25 |  | 0.001 | printed | text in front of table 4 |
| image | paraxial image behind the last surface |  | 11.000007 | mm | 0.05 | printed | WD, head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: a quarter of the printed 0.75 at the wafer.
- Field: half of the printed diameter of the image circle.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
