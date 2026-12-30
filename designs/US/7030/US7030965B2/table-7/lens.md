# Lithography lens for 157 nm with four mirrors, 4 times smaller, NA 0.845

- lens: US7030965B2/table-7
- source: US7030965B2
- example: Seventh embodiment, Table (7), FIG. 17, in text.md
- type: lithography, mirrors and lenses
- elements: 27
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.845
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon, for the light of the fluorine laser. Two parts with
two concave mirrors each keep the colors together, and a third part of lenses makes the small image.
All 23 lenses are of calcium fluoride and stand on one straight axis; 7 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 64.313122 from surface 1.
- Stop: 17.1 behind surface 40, calculated.
- Numerical aperture at the object 0.21125.
- Field: image heights up to 18.
- Image: surface 55, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 633.3556 | 29.362563 | CaF2 |  |
| 2 | sphere | -297.41454 | 217.631552 | air |  |
| 3 | sphere | -376.41908 | -187.631552 | mirror | concave mirror |
| 4 | sphere | -1719.92425 | 217.631552 | mirror | convex mirror |
| 5 | sphere | 1020.41099 | 44.070507 | CaF2 |  |
| 6 | sphere | -406.99116 | 1 | air |  |
| 7 | sphere | 426.60624 | 46.118329 | CaF2 |  |
| 8 | even asphere | -604.42303 | 465.826853 | air |  |
| 9 | sphere | -401.62011 | 20 | CaF2 |  |
| 10 | sphere | -2157.31867 | 6.871072 | air |  |
| 11 | sphere | -632.50781 | -6.871072 | mirror | concave mirror |
| 12 | sphere | -2157.31867 | -20 | CaF2 |  |
| 13 | sphere | -401.62011 | -401.565841 | air |  |
| 14 | sphere | 163.07026 | -20 | CaF2 |  |
| 15 | sphere | 512.54817 | -14.261012 | air |  |
| 16 | sphere | 296.41597 | 14.261013 | mirror | concave mirror |
| 17 | sphere | 512.54817 | 20 | CaF2 |  |
| 18 | sphere | 163.07026 | 458.436913 | air |  |
| 19 | even asphere | 8910.30168 | 26.990021 | CaF2 |  |
| 20 | sphere | -390.02333 | 1 | air |  |
| 21 | sphere | 154.6168 | 27.437462 | CaF2 |  |
| 22 | sphere | 266.36618 | 10.83848 | air |  |
| 23 | sphere | 578.36195 | 20 | CaF2 |  |
| 24 | sphere | 156.58391 | 10 | air |  |
| 25 | sphere | 200.15045 | 20 | CaF2 |  |
| 26 | even asphere | 355.24067 | 10 | air |  |
| 27 | sphere | 199.94207 | 20 | CaF2 |  |
| 28 | sphere | 565.8799 | 165.714184 | air |  |
| 29 | sphere | 1057.1861 | 20 | CaF2 |  |
| 30 | sphere | 132.35645 | 30.141989 | air |  |
| 31 | sphere | -325.8957 | 21.445301 | CaF2 |  |
| 32 | sphere | -460.40857 | 1 | air |  |
| 33 | sphere | 180.42036 | 25 | CaF2 |  |
| 34 | even asphere | 290.73962 | 15.607903 | air |  |
| 35 | sphere | 153.52191 | 54.725337 | CaF2 |  |
| 36 | sphere | -377.47953 | 10 | air |  |
| 37 | sphere | -596.7896 | 16.523215 | CaF2 |  |
| 38 | sphere | -292.8303 | 4.261011 | air |  |
| 39 | sphere | -234.60209 | 20 | CaF2 |  |
| 40 | sphere | -317.15396 | 19.987264 | air |  |
| 41 | even asphere | -596.23286 | 16 | CaF2 |  |
| 42 | sphere | -10714.58691 | 1 | air |  |
| 43 | sphere | 201.1133 | 20.217332 | CaF2 |  |
| 44 | sphere | 561.52434 | 5 | air |  |
| 45 | sphere | 161.81186 | 41.142108 | CaF2 |  |
| 46 | even asphere | -311.48442 | 7.344549 | air |  |
| 47 | sphere | -177.28368 | 15 | CaF2 |  |
| 48 | sphere | -264.46461 | 1 | air |  |
| 49 | sphere | 114.47887 | 21.221832 | CaF2 |  |
| 50 | even asphere | 284.7946 | 1 | air |  |
| 51 | sphere | 87.32352 | 28.536749 | CaF2 |  |
| 52 | sphere | 301.26342 | 4 | air |  |
| 53 | sphere | 149.71418 | 26.671264 | CaF2 |  |
| 54 | sphere | 1921.15947 | 6 | air |  |
| 55 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.18332E-08 | -9.01477E-14 | 4.56579E-19 | 5.00107E-24 |
| 19 | 0 | 3.62526E-08 | -3.25425E-13 | -7.15942E-18 | 9.38233E-23 |
| 26 | 0 | 7.84516E-08 | 1.32181E-12 | 3.90546E-17 | 1.94862E-21 |
| 34 | 0 | 7.7074E-08 | 1.08454E-12 | -1.41384E-17 | -1.54327E-21 |
| 41 | 0 | -1.11168E-07 | -4.59164E-12 | -1.79391E-16 | -6.27753E-21 |
| 46 | 0 | -8.06181E-08 | 9.79363E-12 | -4.32122E-16 | 3.53438E-21 |
| 50 | 0 | 1.7155E-07 | -5.06941E-12 | 1.72612E-15 | -9.07247E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.845 |  | 0.0084 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not print where it is in this lens. In the lenses where the table names it,
  the stop lies so that the side of the wafer is telecentric, to a few millimeters. A ray that
  arrives parallel to the axis was traced back from the wafer. It crosses the axis 17.1 mm behind
  surface 40, so the stop is taken there.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow
  rectangle of 22 x 4 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.845 at the image is printed. The one at the object is this
  times the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
