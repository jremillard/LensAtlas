# Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.8

- lens: US7030965B2/table-3
- source: US7030965B2
- example: Third embodiment, Table (3), FIG. 8, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.8
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon, for the light of the fluorine laser. Two parts with
two concave mirrors each keep the colors together, and a third part of lenses makes the small image.
All 18 lenses are of calcium fluoride and stand on one straight axis; 7 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 115.557292 from surface 1.
- Stop: surface 31.
- Numerical aperture at the object 0.16.
- Field: image heights up to 18.
- Image: surface 44, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 637.80078 | 35.884968 | CaF2 |  |
| 2 | sphere | -384.35892 | 264.955326 | air |  |
| 3 | sphere | -649.27643 | -234.955326 | mirror | concave mirror |
| 4 | sphere | 1823.09082 | 264.955326 | mirror | concave mirror |
| 5 | sphere | 801.77882 | 37.945664 | CaF2 |  |
| 6 | sphere | -494.28706 | 3.445777 | air |  |
| 7 | sphere | 369.7021 | 39.503113 | CaF2 |  |
| 8 | even asphere | -792.94351 | 343.865788 | air |  |
| 9 | sphere | -1937.5983 | -284.229026 | mirror | concave mirror |
| 10 | sphere | 155.49061 | -12.344063 | CaF2 |  |
| 11 | sphere | 512.20865 | -17.292699 | air |  |
| 12 | sphere | 227.77903 | 17.292699 | mirror | concave mirror |
| 13 | sphere | 512.20865 | 12.344063 | CaF2 |  |
| 14 | sphere | 155.49061 | 314.229026 | air |  |
| 15 | sphere | -689.77068 | 17.668624 | CaF2 |  |
| 16 | sphere | -259.40459 | 1 | air |  |
| 17 | sphere | 8014.40173 | 18.997331 | CaF2 |  |
| 18 | sphere | -384.3048 | 56.716677 | air |  |
| 19 | even asphere | -1649.43052 | 30 | CaF2 |  |
| 20 | sphere | -393.58799 | 164.724808 | air |  |
| 21 | sphere | 631.85472 | 15 | CaF2 |  |
| 22 | sphere | 150.20509 | 19.656249 | air |  |
| 23 | sphere | 538.55887 | 15 | CaF2 |  |
| 24 | sphere | 1467.74312 | 31.821291 | air |  |
| 25 | sphere | 165.43316 | 25.293398 | CaF2 |  |
| 26 | even asphere | 367.95233 | 6.929525 | air |  |
| 27 | sphere | 350.71428 | 45.314099 | CaF2 |  |
| 28 | sphere | -265.00281 | 45.939883 | air |  |
| 29 | even asphere | -222.47865 | 20 | CaF2 |  |
| 30 | sphere | -254.36058 | 1 | air |  |
| 31 | sphere | infinity | 14.234702 | air | diaphragm |
| 32 | even asphere | -300.54174 | 30 | CaF2 |  |
| 33 | sphere | -831.2028 | 1 | air |  |
| 34 | sphere | 202.3955 | 41.149482 | CaF2 |  |
| 35 | even asphere | -341.32295 | 1 | air |  |
| 36 | sphere | 135.74819 | 60.768405 | CaF2 |  |
| 37 | even asphere | 873.19608 | 4.92045 | air |  |
| 38 | sphere | 95.14679 | 23.732322 | CaF2 |  |
| 39 | sphere | 382.32196 | 4.152784 | air |  |
| 40 | sphere | -7890.70221 | 15 | CaF2 |  |
| 41 | sphere | 554.20021 | 1.823828 | air |  |
| 42 | sphere | 164.57547 | 17.998214 | CaF2 |  |
| 43 | sphere | 21350.595 | 6 | air |  |
| 44 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.20134E-08 | -1.41075E-13 | 1.91837E-18 | -1.69436E-23 |
| 19 | 0 | -1.53558E-08 | -7.50057E-14 | -1.10884E-17 | 3.25196E-23 |
| 26 | 0 | 4.94425E-08 | 7.07114E-13 | 1.76474E-17 | 6.15523E-22 |
| 29 | 0 | -7.55499E-09 | 3.21947E-12 | -5.96697E-18 | 4.57591E-21 |
| 32 | 0 | -5.09707E-08 | -4.26764E-12 | 5.76131E-18 | -6.91255E-21 |
| 35 | 0 | 2.8314E-10 | 9.15262E-13 | 2.66523E-17 | 1.12707E-22 |
| 37 | 0 | 4.43648E-08 | 3.54423E-12 | 3.51861E-17 | -2.06407E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the aperture stop.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow
  rectangle of 20 x 5 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
