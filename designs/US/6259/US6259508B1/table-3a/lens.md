# Lithography lens for 248 nm, NA 0.8, working example 3

- lens: US6259508B1/table-3a
- source: US6259508B1
- example: Tables 3A and 3B, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.8
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Projection optical system and exposure apparatus and method". A high numerical aperture
with a few aspheric surfaces. All lenses are of quartz.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 56.947 from surface 1.
- Stop: surface 42.
- Numerical aperture at the object 0.2.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -295.194 | 13 | 1.50839 |  |
| 2 | 307.09 | 11.543 | air |  |
| 3 | 2094.974 | 20.585 | 1.50839 |  |
| 4 | -308.498 | 1 | air |  |
| 5 | 798.586 | 25.527 | 1.50839 |  |
| 6 | -348.935 | 1 | air |  |
| 7 | 421.955 | 28.789 | 1.50839 |  |
| 8 | -335.489 | 1 | air |  |
| 9 | 281.085 | 17 | 1.50839 |  |
| 10 | 210.236 | 3.852 | air |  |
| 11 | 248.819 | 31.665 | 1.50839 |  |
| 12 | -312.999 | 1 | air |  |
| 13 | -2000 | 12.729 | 1.50839 |  |
| 14 | 150.843 | 27.217 | air |  |
| 15 | -203.928 | 12 | 1.50839 |  |
| 16 | 167.173 | 26.604 | air |  |
| 17 | -208.236 | 12.5 | 1.50839 |  |
| 18 | 957.666 | 24.946 | air | asphere |
| 19 | -147.06 | 18 | 1.50839 |  |
| 20 | -378.007 | 7.483 | air |  |
| 21 | -258.912 | 25.237 | 1.50839 |  |
| 22 | -168.885 | 1 | air |  |
| 23 | infinity | 40.27 | 1.50839 |  |
| 24 | -266.905 | 1 | air |  |
| 25 | 1909 | 44.411 | 1.50839 |  |
| 26 | -318.771 | 1 | air |  |
| 27 | 281.823 | 48.046 | 1.50839 |  |
| 28 | -2703.904 | 1 | air |  |
| 29 | 173.11 | 46.118 | 1.50839 |  |
| 30 | 491.765 | 23.296 | air |  |
| 31 | 475.493 | 20.366 | 1.50839 |  |
| 32 | 120.322 | 46.663 | air |  |
| 33 | -209.981 | 12 | 1.50839 | asphere |
| 34 | 197 | 45.464 | air |  |
| 35 | -114.299 | 12.85 | 1.50839 |  |
| 36 | -5000 | 11.908 | air |  |
| 37 | -478.278 | 42.997 | 1.50839 | asphere |
| 38 | -169.87 | 4.26 | air |  |
| 39 | infinity | 8.837 | air |  |
| 40 | 683.041 | 40.543 | 1.50839 |  |
| 41 | -386.391 | 0 | air |  |
| 42 | infinity | 8.716 | air | stop |
| 43 | 1378.469 | 47.021 | 1.50839 |  |
| 44 | -287.893 | 17.279 | air |  |
| 45 | -214.067 | 27.25 | 1.50839 |  |
| 46 | -277.449 | 10 | air |  |
| 47 | 260.145 | 42.695 | 1.50839 |  |
| 48 | 1760.879 | 1 | air |  |
| 49 | 189.25 | 38.807 | 1.50839 |  |
| 50 | 444.163 | 1 | air |  |
| 51 | 180 | 27.895 | 1.50839 |  |
| 52 | 297.607 | 1 | air |  |
| 53 | 155.389 | 32.579 | 1.50839 |  |
| 54 | 496.127 | 4.141 | air | asphere |
| 55 | 712.002 | 27.982 | 1.50839 |  |
| 56 | 65.481 | 4.652 | air |  |
| 57 | 66 | 59.959 | 1.50839 |  |
| 58 | 441.381 | 7.678 | air |  |

The number in the material column is the index at 248.4 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 18 | 0 | -2.65532E-08 | -4.16828E-13 | 5.01741E-18 | -6.52068E-21 | 7.82794E-25 | -6.18178E-29 |
| 33 | 0.861651 | -7.8482E-09 | 3.01423E-12 | 9.70754E-17 | 1.62617E-21 | -2.56672E-25 | 1.42087E-29 |
| 37 | 2.804972 | -8.77018E-09 | -4.80478E-13 | -3.02578E-18 | -2.74308E-21 | 2.11317E-25 | -1.37915E-29 |
| 54 | 0 | 5.23214E-10 | 1.19414E-12 | -5.86228E-17 | 1.24893E-21 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.8. The one at the object is
  calculated with the magnification.
- Field: 26.4 mm is the diameter on the wafer. The height is half of it.
- With NA 0.8 the path difference on the axis is 0.042 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
