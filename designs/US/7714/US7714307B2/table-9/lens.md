# Mirror lens for extreme ultraviolet lithography, 8 mirrors, NA 0.4

- lens: US7714307B2/table-9
- source: US7714307B2
- example: Tables 7 to 11, Fig. 30, in text.md
- type: lithography, mirrors
- elements: 8
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.4
- wavelength_um: 0.0134
- reading: AI

## Description

A ring field projection system of 8 aspheric mirrors for 13.4 nm by ASML, from the patent "Method of
designing a projection system, lithographic apparatus and device manufacturing method". It pictures
a mask four times smaller on a wafer, one narrow ring at a time.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 13.4 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500.8243 from surface 1.
- Stop: surface 2.
- Aperture: numerical aperture 0.4. It is printed for the side of the image.
- Field: image heights up to 29.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -412.8448 | -145.5591 | mirror |  |
| 2 | even asphere | -207.5412 | 205.9176 | mirror | aperture stop |
| 3 | even asphere | -600.5993 | -318.9442 | mirror |  |
| 4 | even asphere | -68944 | 610.0009 | mirror |  |
| 5 | even asphere | -708.809 | -228.2049 | mirror |  |
| 6 | even asphere | -1785.61 | 244.5 | mirror |  |
| 7 | even asphere | 279.5399 | -229.519 | mirror |  |
| 8 | even asphere | 284.0269 | 250.0008 | mirror |  |
| 9 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | -4.7933E-09 | 4.1498E-14 | -1.4112E-19 | -9.3179E-24 | 1.9103E-28 |
| 2 | -1 | -9.7923E-09 | 1.3794E-12 | 1.3993E-16 | 9.7324E-20 | 0 |
| 3 | -1 | -3.0962E-09 | -8.41E-16 | -3.9728E-20 | -8.281E-25 | 1.0759E-29 |
| 4 | -1 | -4.1446E-09 | 2.2188E-14 | -4.1285E-18 | 1.162E-22 | -2.0614E-27 |
| 5 | -1 | -1.6868E-09 | 9.5153E-15 | -1.2393E-19 | 5.0798E-25 | 0 |
| 6 | -1 | -7.4658E-09 | -2.3282E-13 | 9.6627E-18 | -3.0365E-22 | 3.4264E-27 |
| 7 | -1 | 9.0763E-08 | -2.0467E-12 | 3.3919E-16 | 1.1278E-20 | -5.5313E-25 |
| 8 | -1 | 5.7961E-09 | 3.9097E-14 | 3.3856E-19 | 2.477E-24 | 5.5432E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | 0.25 |  | 0.0008 | printed | Table 11 |
| bf | paraxial image distance from the last mirror |  | 250.0008 | mm | 0.03 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is a narrow ring from 28.5 to 29.5 mm on the wafer. On the axis the mirrors stand in
  each other's way; the light is traced there only to check the table.
- Misprint corrected: coefficient d of mirror 4 (the term with r^10) is printed -1.162e-022 and
  taken as +1.162e-022. Set free, this number alone brings the light of the ring field together, and
  it comes out as +1.1619e-22; the blur on the wafer falls from 1.2 mm to below 0.0001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.4 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification 0.25), and the patent gives the
  numerical aperture where the picture is.
