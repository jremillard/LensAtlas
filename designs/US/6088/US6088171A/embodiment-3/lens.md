# Lithography lens for 193 nm, NA 0.6, 1/4, of quartz and fluorite, embodiment 3

- lens: US6088171A/embodiment-3
- source: US6088171A
- example: Embodiment 3, Table 3, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.6
- wavelength_um: 0.1934
- reading: AI

## Description

A lens that prints the pattern of a chip on a wafer at a quarter of its size, by Nikon. It works
with the deep ultraviolet light of an argon fluoride laser (193.4 nm). Some lenses are fluorite
instead of quartz glass, so the laser may be a little less pure in color (0.001 nm).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 193.4 nm, the wavelength of the laser. The patent prints no Abbe number.

## System

- Object at a distance of 103.390978 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.4.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -453.18731 | 17 | 1.56019 | SiO2 |
| 2 | 370.52697 | 13.613089 | air |  |
| 3 | 710.84358 | 26 | 1.56019 | SiO2 |
| 4 | -350.782 | 1 | air |  |
| 5 | 367.53957 | 28 | 1.56019 | SiO2 |
| 6 | -567.4754 | 1 | air |  |
| 7 | 289.50734 | 29 | 1.56019 | SiO2 |
| 8 | -899.09021 | 1 | air |  |
| 9 | 199.45895 | 23 | 1.56019 | SiO2 |
| 10 | 103.612 | 15.764153 | air |  |
| 11 | 188.56105 | 25.8 | 1.56019 | SiO2 |
| 12 | -574.20881 | 4.242446 | air |  |
| 13 | 3000 | 16.61684 | 1.56019 | SiO2 |
| 14 | 118.18165 | 21.762847 | air |  |
| 15 | -336.11504 | 15 | 1.56019 | SiO2 |
| 16 | 161.39927 | 25.871656 | air |  |
| 17 | -120.57109 | 15 | 1.56019 | SiO2 |
| 18 | infinity | 33.99581 | air | CaF2 |
| 19 | -2985.44349 | 36.97923 | 1.56019 | SiO2 |
| 20 | -150.1055 | 11.68359 | air |  |
| 21 | -122.25791 | 28 | 1.56019 | SiO2 |
| 22 | -204.992 | 1 | air |  |
| 23 | infinity | 29.24 | 1.56019 | SiO2 |
| 24 | -312.57215 | 1 | air |  |
| 25 | 965.45342 | 27 | 1.56019 | SiO2 |
| 26 | -643.40298 | 1 | air |  |
| 27 | 258.6745 | 39 | 1.50138 | CaF2 |
| 28 | -2967.14698 | 1 | air |  |
| 29 | 246.35328 | 35.6 | 1.50138 | CaF2 |
| 30 | -2970.04481 | 1 | air |  |
| 31 | infinity | 24 | 1.56019 | SiO2 |
| 32 | 157.63171 | 10.667015 | air |  |
| 33 | 234.15227 | 17 | 1.56019 | SiO2 |
| 34 | 157.6618 | 32.592494 | air |  |
| 35 | -200.72428 | 15 | 1.56019 | SiO2 |
| 36 | 432.89447 | 37.939196 | air |  |
| 37 | infinity | 24.4 | air | stop |
| 38 | -175.71116 | 17 | 1.56019 | SiO2 |
| 39 | -2985.98357 | 1 | air |  |
| 40 | -2985.997 | 35.5 | 1.50138 | CaF2 |
| 41 | -189.63629 | 1 | air |  |
| 42 | -3000 | 24.4 | 1.56019 | SiO2 |
| 43 | -350.29744 | 1 | air |  |
| 44 | 362.38815 | 46.5 | 1.50138 | CaF2 |
| 45 | -361.31567 | 10.87 | air |  |
| 46 | -251.97148 | 23 | 1.56019 | SiO2 |
| 47 | -662.28158 | 1 | air |  |
| 48 | 238.987 | 38.1 | 1.50138 | CaF2 |
| 49 | 1994.63265 | 1 | air |  |
| 50 | 211.51173 | 33.4 | 1.50138 | CaF2 |
| 51 | 720 | 1 | air |  |
| 52 | 129.92966 | 46 | 1.50138 | CaF2 |
| 53 | 669.85166 | 2.783304 | air |  |
| 54 | 970.74182 | 19.986222 | 1.56019 | SiO2 |
| 55 | 78.2021 | 6.273142 | air |  |
| 56 | 86.12755 | 32.522737 | 1.56019 | SiO2 |
| 57 | 230 | 2.86248 | air |  |
| 58 | 232.22064 | 44.183443 | 1.56019 | SiO2 |
| 59 | 350.03691 | 19.466219 | air |  |

Materials are the index at 193.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.25 |  | 0.001 | printed | text |
| image | distance from the last surface to the paraxial image |  | 19.466219 | mm | 0.06 | printed | table |
| f | focal length | total length divided by the printed L/f | 1022.5 | mm | 2 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the radius of surface 12 is printed -547.20881. Two digits are swapped: with -574.20881
  the magnification is -0.25000 (printed 1/4) and not -0.2514, and the image lies at the printed
  distance.
- Indices at 193.4 nm as printed in the text: quartz 1.56019, fluorite 1.50138.
- The aperture is the printed 0.6 at the wafer.
- The table was read by an AI from the text of the patent and traced before it was taken.
