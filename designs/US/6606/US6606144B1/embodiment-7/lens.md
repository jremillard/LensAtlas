# Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres

- lens: US6606144B1/embodiment-7
- source: US6606144B1
- example: Seventh Embodiment, table 8 in text.md
- type: lithography, lenses
- elements: 28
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
- Refractive indices are at the wavelength of the laser, 193.3 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 63.749746 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 13.75.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -396.81755 | 15.164101 | SiO2 |  |
| 2 | 318.45576 | 29.207879 | air |  |
| 3 | 732.28117 | 25.666287 | SiO2 |  |
| 4 | -379.10485 | 1 | air |  |
| 5 | 525.04598 | 29.799021 | SiO2 |  |
| 6 | -386.12241 | 1 | air |  |
| 7 | 296.71481 | 27.521447 | SiO2 |  |
| 8 | -1834.92841 | 1 | air |  |
| 9 | 178.21689 | 15 | SiO2 |  |
| 10 | 128.82838 | 30.50721 | air |  |
| 11 | -912.34305 | 18.141324 | SiO2 |  |
| 12 | -290.65675 | 1 | air |  |
| 13 | 2184.51382 | 47.40547 | SiO2 |  |
| 14 | 188.39849 | 24.667168 | air |  |
| 15 | -180.63293 | 15 | SiO2 |  |
| 16 | 308.32087 | 19.189943 | air |  |
| 17 | -233.12081 | 15 | SiO2 |  |
| 18 | 439.39083 | 32.120556 | air |  |
| 19 | -336.14512 | 15 | SiO2 | asphere |
| 20 | -2278.87871 | 10.459773 | air |  |
| 21 | -456.23451 | 24.690274 | SiO2 |  |
| 22 | -254.53495 | 1 | air |  |
| 23 | 2814.34795 | 54.862219 | SiO2 |  |
| 24 | -244.85996 | 1 | air |  |
| 25 | -1839.77632 | 33.926267 | SiO2 |  |
| 26 | -387.77935 | 1 | air |  |
| 27 | 350 | 44.271958 | CaF2 |  |
| 28 | 22107.52832 | 1 | air |  |
| 29 | 254.93631 | 55.237937 | SiO2 |  |
| 30 | -6319.95498 | 31.357005 | air |  |
| 31 | 664.06027 | 18.849345 | SiO2 |  |
| 32 | 185.98655 | 69.207456 | air |  |
| 33 | -174.3416 | 15 | SiO2 | asphere |
| 34 | 227.17956 | 38.807665 | air |  |
| 35 | -241.621 | 15 | SiO2 |  |
| 36 | 4079.61757 | 15.799849 | air | asphere |
| 37 | -376.03072 | 39.9646 | CaF2 |  |
| 38 | -218.60371 | 1 | air |  |
| 39 | infinity | 6.289754 | air | stop |
| 40 | 1034.55937 | 49.970241 | CaF2 |  |
| 41 | -321.64602 | 1 | air |  |
| 42 | 468.84931 | 48.186456 | CaF2 |  |
| 43 | -704.77302 | 17.319103 | air |  |
| 44 | -346.54415 | 25 | SiO2 |  |
| 45 | -611.18135 | 5.972669 | air |  |
| 46 | 506.91799 | 50 | SiO2 |  |
| 47 | -1493.04288 | 6.590003 | air |  |
| 48 | 277.37401 | 50 | CaF2 |  |
| 49 | 1289.1136 | 7.965482 | air |  |
| 50 | 179.54228 | 44.409645 | CaF2 |  |
| 51 | 446.48076 | 1.057673 | air |  |
| 52 | 182.12642 | 32.279024 | CaF2 |  |
| 53 | 558.39361 | 8.108756 | air |  |
| 54 | -10831.21505 | 50 | SiO2 |  |
| 55 | 322.39407 | 2.037539 | air |  |
| 56 | 399.72415 | 50 | SiO2 |  |
| 57 | -1901.87993 | 13.389654 | air |  |

CaF2 is calcium fluoride with the index 1.501455; SiO2 is fused silica with the index 1.560326.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 19 | 0 | 8.94266E-09 | 4.74065E-13 | 1.52423E-17 | 3.02088E-22 | 2.57776E-26 | -1.00658E-31 |
| 33 | 0.316202 | 4.72957E-09 | 2.40757E-12 | -2.15896E-17 | 2.17268E-21 | -7.36783E-26 | 3.36149E-30 |
| 36 | 0 | -1.55031E-08 | 6.22128E-13 | -2.59658E-17 | 9.43107E-22 | -2.88354E-26 | 3.60267E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, with sign |  | -0.25 |  | 0.001 | printed | text in front of table 4 |
| image | paraxial image behind the last surface |  | 13.389654 | mm | 0.05 | printed | WD, head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: a quarter of the printed 0.75 at the wafer.
- Field: half of the printed diameter of the image circle.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
