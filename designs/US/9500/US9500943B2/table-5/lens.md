# Immersion lithography system with 4 mirrors, 5:1, NA 1.2, fourth example

- lens: US9500943B2/table-5
- source: US9500943B2
- example: Fourth example, Tables 5 and 6, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 1.2
- wavelength_um: 0.193306
- reading: AI

## Description

A catadioptric projection system by Nikon for printing computer chips with light of 193 nm and a
liquid between lens and wafer, from the patent "Projection optical system, exposure apparatus, and
exposure method". 4 mirrors in the first part correct color and field curvature; the picture is a
field beside the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.306 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 74.5841 from surface 1.
- Stop: surface 27.
- Aperture: numerical aperture 1.2. It is printed for the side of the image.
- Field: image heights up to 17.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8 | 1.5603261 |  |
| 2 | sphere | infinity | 33 | air |  |
| 3 | even asphere | -257.430738 | 22.9375 | 1.5603261 |  |
| 4 | sphere | -238.83712 | 1 | air |  |
| 5 | sphere | 226.6845 | 59.5357 | 1.5603261 |  |
| 6 | sphere | -908.69406 | 202.748 | air |  |
| 7 | sphere | -165.20501 | 20 | 1.5603261 |  |
| 8 | sphere | -669.93146 | 45.4417 | air |  |
| 9 | even asphere | -268.55154 | -45.4417 | mirror |  |
| 10 | sphere | -669.93146 | -20 | 1.5603261 |  |
| 11 | sphere | -165.20501 | -182.748 | air |  |
| 12 | even asphere | -1101.443 | 476.5531 | mirror |  |
| 13 | sphere | -410.99944 | -182.7518 | mirror |  |
| 14 | even asphere | -392.236848 | 164.9642 | mirror |  |
| 15 | even asphere | -971.543491 | 28.4827 | 1.5603261 |  |
| 16 | sphere | 239.45495 | 38.2383 | air |  |
| 17 | sphere | -497.63245 | 20 | 1.5603261 |  |
| 18 | even asphere | 184.790282 | 89.6638 | air |  |
| 19 | even asphere | 971.788966 | 48.7904 | 1.5603261 |  |
| 20 | sphere | -290.43245 | 1 | air |  |
| 21 | sphere | 1036.93127 | 60 | 1.5603261 |  |
| 22 | sphere | 1015.63994 | 19.7285 | air |  |
| 23 | sphere | -2533.07822 | 63.4343 | 1.5603261 |  |
| 24 | sphere | -278.02969 | 31.4485 | air |  |
| 25 | sphere | -1388.36824 | 40.8485 | 1.5603261 |  |
| 26 | even asphere | -7949.758 | 1 | air |  |
| 27 | sphere | infinity | 1 | air | aperture stop |
| 28 | sphere | 479.05778 | 35.6437 | 1.5603261 |  |
| 29 | sphere | 1637.29836 | 1 | air |  |
| 30 | sphere | 329.32813 | 44.1312 | 1.5603261 |  |
| 31 | sphere | 1053.3753 | 1 | air |  |
| 32 | sphere | 200.35146 | 57.3982 | 1.5603261 |  |
| 33 | sphere | 515.50441 | 1 | air |  |
| 34 | sphere | 118.38756 | 60.5521 | 1.5603261 |  |
| 35 | even asphere | 247.968518 | 1 | air |  |
| 36 | sphere | 81.03425 | 37.8815 | 1.5014548 |  |
| 37 | even asphere | 94.258347 | 1 | air |  |
| 38 | sphere | 81.71932 | 35.7388 | 1.5014548 |  |
| 39 | sphere | infinity | 1 | 1.43664 | water |
| 40 | sphere | infinity |  |  | image |

Materials are given by index: 1.5603261 is fused silica, 1.5014548 calcium fluoride, the last one
the liquid.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.22245E-08 | 1.47956E-13 | -1.47977E-17 | 1.83827E-21 | -3.79672E-26 | 6.22409E-31 |
| 9 | 0 | -1.37639E-09 | -9.27463E-14 | -2.38568E-18 | -4.7873E-22 | 4.14849E-26 | -2.22906E-30 |
| 12 | 0 | -4.17158E-09 | 1.5309E-13 | -4.47592E-18 | 4.68099E-22 | -2.64998E-26 | 6.1222E-31 |
| 14 | 0 | 1.56073E-09 | 1.95837E-14 | 1.84638E-18 | -8.80727E-23 | 1.81493E-27 | -1.48191E-32 |
| 15 | 0 | -3.82817E-11 | 1.56504E-13 | -2.89929E-16 | 1.684E-20 | -5.96465E-25 | 1.20191E-29 |
| 18 | 0 | 3.81649E-08 | -1.10034E-12 | -3.6909E-16 | 1.33858E-20 | 6.34523E-25 | -3.45549E-29 |
| 19 | 0 | -3.14004E-08 | 2.87908E-13 | -1.32597E-17 | 2.02315E-22 | -5.49818E-27 | -4.9709E-32 |
| 26 | 0 | -5.2126E-09 | -2.97679E-14 | -4.97667E-19 | 1.15081E-23 | -9.40202E-29 | 5.04787E-34 |
| 35 | 0 | 4.99776E-08 | -8.99272E-13 | 6.60787E-17 | 4.38434E-22 | -4.24581E-26 | 4.81058E-30 |
| 37 | 0 | 2.60785E-07 | 4.7805E-11 | 5.21548E-15 | 1.26891E-18 | 1.53552E-22 | 4.32477E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 1 | mm | 0.002 | printed | Table 5 |
| magnification | lateral magnification |  | 0.2 |  | 0.0002 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: surface 6 is marked as a mirror, but it is the back of a lens; the term with
  r^10 of surface 12 is printed 4.88099e-22 and taken as 4.68099e-22. Without these corrections the
  light of the exposed field does not come together; each of them was found by setting the printed
  numbers free one after the other.
- Traced in space at the full numerical aperture, points of the wafer 13.5 and 17.5 mm from the axis
  are sharp to 0.006 and 0.005 waves rms after focusing, and their heights follow within 0.01 µm.
- On the axis the mirrors stand in the way; the axis is used only to check the table.
- Surfaces called ASP in the patent are printed with their curvature; the radii here are calculated
  from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 1.2 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification 0.2), and the patent gives the
  numerical aperture where the picture is.
