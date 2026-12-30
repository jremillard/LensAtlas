# Lithography lens with four mirrors on one axis for 157 nm, NA 0.75

- lens: US6636350B2/table-3
- source: US6636350B2
- example: Table 3, FIG. 4, in text.md
- type: lithography, mirrors and lenses
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.75
- wavelength_um: 0.15763
- reading: AI

## Description

A five times reducing lens for wafer steppers and scanners, by Carl Zeiss. The first group has four
mirrors and a few lenses next to the second mirror. The second group has only lenses and focuses the
light on the wafer. All parts stand on one axis, no flat mirror and no beam splitter is needed, and
the middle of the beam stays free. The field is a slit beside the axis. All lenses are of calcium
fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.63 nm, the wavelength of the patent: CaF2 1.5593.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 25.2 from surface 1.
- Stop: surface 25.
- Numerical aperture at the object 0.15.
- Field: object heights up to 101.5.
- Image: surface 42, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 272.04659 | 17.967063 | CaF2 |  |
| 2 | sphere | 430.38693 | 376.060423 | air |  |
| 3 | even asphere | -910.28297 | -343.728468 | mirror | concave mirror |
| 4 | sphere | 204.19199 | -5.25 | CaF2 |  |
| 5 | sphere | 626.80115 | -14.709764 | air |  |
| 6 | sphere | 180.8011 | -5.25 | CaF2 |  |
| 7 | sphere | 409.96989 | -7.122191 | air |  |
| 8 | even asphere | 237.40886 | 7.122191 | mirror | concave mirror |
| 9 | sphere | 409.96989 | 5.25 | CaF2 |  |
| 10 | sphere | 180.8011 | 14.709764 | air |  |
| 11 | sphere | 626.80115 | 5.25 | CaF2 |  |
| 12 | sphere | 204.19199 | 524.917809 | air |  |
| 13 | sphere | infinity | 168.980933 | air |  |
| 14 | even asphere | -356.49533 | -146.457429 | mirror | concave mirror |
| 15 | even asphere | -228.54533 | 146.457429 | mirror | concave mirror |
| 16 | sphere | infinity | 16.484112 | air |  |
| 17 | even asphere | 875.73752 | 21 | CaF2 |  |
| 18 | sphere | 156.88423 | 13.188039 | air |  |
| 19 | sphere | 389.92251 | 36.4 | CaF2 |  |
| 20 | sphere | -337.07442 | 11.141472 | air |  |
| 21 | sphere | 185.85909 | 23.538146 | CaF2 |  |
| 22 | sphere | 753.09936 | 18.669637 | air |  |
| 23 | sphere | -265.83545 | 27.849147 | CaF2 |  |
| 24 | sphere | -173.6 | 17.747312 | air |  |
| 25 | sphere | infinity | 0.7 | air | stop |
| 26 | even asphere | 391.12722 | 28 | CaF2 |  |
| 27 | sphere | -638.43054 | 7.256264 | air |  |
| 28 | sphere | -253.22318 | 14 | CaF2 |  |
| 29 | sphere | -1245.0948 | 0.7 | air |  |
| 30 | sphere | 388.41418 | 16.065985 | CaF2 |  |
| 31 | sphere | -8146.73218 | 5.791929 | air |  |
| 32 | sphere | 555.01025 | 32.405007 | CaF2 |  |
| 33 | sphere | -244.5299 | 0.7 | air |  |
| 34 | sphere | 114.78165 | 31.203164 | CaF2 |  |
| 35 | sphere | -1868.59832 | 4.11297 | air |  |
| 36 | sphere | -453.05751 | 11.2 | CaF2 |  |
| 37 | sphere | 448.89716 | 1.095042 | air |  |
| 38 | sphere | 134.42314 | 30.266428 | CaF2 |  |
| 39 | even asphere | 523.87075 | 3.406381 | air |  |
| 40 | sphere | 167.86417 | 23.56117 | CaF2 |  |
| 41 | sphere | infinity | 6.3 | air |  |
| 42 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.5593. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -2.656682 | -3.26647E-09 | 3.31705E-15 | 1.10206E-19 | 1.29992E-24 | -2.53028E-28 | 9.35671E-33 |
| 8 | -0.078203 | 6.35412E-10 | 8.00651E-15 | -1.44355E-22 | 1.7106E-22 | -1.50405E-26 | 1.14525E-30 |
| 14 | 0.35256 | 1.35966E-09 | 1.05253E-14 | 1.92267E-19 | -2.06356E-24 | 4.92049E-29 | -1.57593E-34 |
| 15 | 2.66403 | 2.15234E-08 | 1.06546E-12 | 4.92342E-17 | 4.68147E-21 | -2.57647E-25 | 4.14796E-29 |
| 17 | 0 | -5.53325E-08 | -9.37309E-13 | -4.76822E-17 | 1.73905E-21 | -8.33857E-25 | 6.19058E-29 |
| 26 | -18.719562 | -2.8321E-08 | -4.33536E-12 | 7.27966E-17 | -2.00778E-20 | 1.32891E-24 | -1.18097E-28 |
| 39 | -82.756787 | 6.75698E-08 | -1.84335E-12 | -6.61293E-16 | 5.23702E-19 | -1.6983E-22 | 2.30534E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6.3 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 7 is printed as 709.96898. On the way back the same surface has
  409.96989, and that is right.
- Three terms of the text have no decimal point (A and B of surface 17, F of surface 26). They are
  read as 0.xxx like all others.
- The index of calcium fluoride is not printed for this table. With 1.5593 at 157.63 nm the path
  difference is 0.16 wavelength, with 1.5584 of the first table it is 9.
- The patent calls the lens the third embodiment in the text and the second one in the table.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: the greatest height in the listing (YOB).
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
