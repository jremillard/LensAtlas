# Mirror lens for extreme ultraviolet lithography, 6 mirrors, NA 0.25

- lens: US7714307B2/table-15
- source: US7714307B2
- example: Tables 13 to 16, Fig. 34, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.25
- wavelength_um: 0.013
- reading: AI

## Description

A ring field projection system of 6 aspheric mirrors for 13 nm by ASML, from the patent "Method of
designing a projection system, lithographic apparatus and device manufacturing method". It pictures
a mask four times smaller on a wafer, one narrow ring at a time.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 13 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 629.76 from surface 1.
- Stop: surface 2.
- Aperture: numerical aperture 0.25. It is printed for the side of the image.
- Field: image heights up to 29.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -502.31 | -192.98 | mirror |  |
| 2 | even asphere | -443.57 | 496.91 | mirror | aperture stop |
| 3 | even asphere | -1194.91 | -590.2 | mirror |  |
| 4 | even asphere | 1174.92 | 638.2 | mirror |  |
| 5 | even asphere | 252.84 | -304.93 | mirror |  |
| 6 | even asphere | 379.33 | 353.24 | mirror |  |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | -8.10492E-10 | -2.12812E-15 | 2.00734E-20 | -2.91712E-25 |
| 2 | -1 | 2.52722E-08 | 1.84295E-12 | 7.68723E-17 | 1.92816E-20 |
| 3 | -1 | 3.89102E-11 | -1.20482E-15 | 1.71841E-20 | -1.06109E-25 |
| 4 | -1 | -8.80709E-10 | 4.5218E-14 | -8.11355E-19 | 5.09977E-24 |
| 5 | -1 | 4.19699E-08 | 1.54006E-12 | 5.41277E-17 | 6.47025E-21 |
| 6 | -1 | 2.41059E-09 | 8.97226E-15 | 4.12952E-20 | 2.8001E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | lateral magnification |  | 0.25 |  | 0.0008 | printed | Table 13 |
| bf | paraxial image distance from the last mirror |  | 353.24 | mm | 0.03 | printed | Table 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is a narrow ring from 28.5 to 29.5 mm on the wafer. On the axis the mirrors stand in
  each other's way; the light is traced there only to check the table.
- Traced in space, a point of the ring (28.5, 29.0 and 29.5 mm from the axis) is sharp to about 0.2
  waves of 13 nm after focusing by less than 0.01 mm, and its height on the wafer follows within
  0.0005 mm. The patent prints radii and distances with two decimals only and gives an rms of 0.016
  waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Made clear on 2026-12-30: the numerical aperture 0.25 belongs to the side of the image; LensAtlas
  had not said so. The lens makes the picture smaller (magnification 0.25), and the patent gives the
  numerical aperture where the picture is.
