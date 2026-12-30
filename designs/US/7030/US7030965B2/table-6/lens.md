# Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.8

- lens: US7030965B2/table-6
- source: US7030965B2
- example: Sixth embodiment, Table (6), FIG. 14, in text.md
- type: lithography, mirrors and lenses
- elements: 25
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
All 21 lenses are of calcium fluoride and stand on one straight axis; 7 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 35.
- Numerical aperture at the object 0.16.
- Field: image heights up to 18.
- Image: surface 50, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 419.18852 | 19.580407 | CaF2 |  |
| 2 | sphere | 1680.57391 | 254.993608 | air |  |
| 3 | sphere | -489.61861 | -224.993608 | mirror | concave mirror |
| 4 | sphere | 2084.90414 | 254.993608 | mirror | concave mirror |
| 5 | sphere | -1514.77737 | 69.985952 | CaF2 |  |
| 6 | sphere | -244.82172 | 1 | air |  |
| 7 | sphere | 364.28042 | 32.967769 | CaF2 |  |
| 8 | even asphere | -3138.44099 | 509.623508 | air |  |
| 9 | sphere | -2184.60801 | -442.83511 | mirror | concave mirror |
| 10 | sphere | 149.68327 | -20 | CaF2 |  |
| 11 | sphere | 559.08929 | -16.788398 | air |  |
| 12 | sphere | 263.00265 | 16.788398 | mirror | concave mirror |
| 13 | sphere | 559.08929 | 20 | CaF2 |  |
| 14 | sphere | 149.68327 | 472.83511 | air |  |
| 15 | even asphere | 1889.70924 | 23 | CaF2 |  |
| 16 | sphere | -264.21722 | 1 | air |  |
| 17 | sphere | 233.99661 | 35.823627 | CaF2 |  |
| 18 | sphere | -619.37646 | 38.987456 | air |  |
| 19 | sphere | -5441.96593 | 20 | CaF2 |  |
| 20 | sphere | 502.25155 | 1 | air |  |
| 21 | sphere | 182.75539 | 20 | CaF2 |  |
| 22 | even asphere | 97.20773 | 1.457183 | air |  |
| 23 | sphere | 97.56626 | 26.063961 | CaF2 |  |
| 24 | sphere | 183.48181 | 23.001316 | air |  |
| 25 | sphere | -240.13113 | 20 | CaF2 |  |
| 26 | sphere | 145.02922 | 19.973246 | air |  |
| 27 | sphere | -950.10258 | 21 | CaF2 |  |
| 28 | sphere | -183.48772 | 69.067372 | air |  |
| 29 | sphere | 126.47126 | 23.315183 | CaF2 |  |
| 30 | even asphere | 187.64534 | 7.841194 | air |  |
| 31 | sphere | 217.50174 | 40.946892 | CaF2 |  |
| 32 | sphere | -326.63509 | 22.449513 | air |  |
| 33 | sphere | -196.62797 | 20 | CaF2 |  |
| 34 | sphere | -267.67602 | 10 | air |  |
| 35 | sphere | infinity | 12.422431 | air | diaphragm |
| 36 | even asphere | -340 | 16 | CaF2 |  |
| 37 | sphere | -248.5199 | 1 | air |  |
| 38 | sphere | 156.19975 | 43.01845 | CaF2 |  |
| 39 | even asphere | -324.35639 | 5.121067 | air |  |
| 40 | sphere | -177.96849 | 15 | CaF2 |  |
| 41 | sphere | -358.98302 | 1 | air |  |
| 42 | sphere | 107.39866 | 29.810536 | CaF2 |  |
| 43 | even asphere | -5286.38967 | 1 | air |  |
| 44 | sphere | 88.60392 | 20 | CaF2 |  |
| 45 | sphere | 178.21372 | 1 | air |  |
| 46 | sphere | 177.28766 | 17.334341 | CaF2 |  |
| 47 | sphere | 131.47878 | 1.213668 | air |  |
| 48 | sphere | 131.32841 | 15.001321 | CaF2 |  |
| 49 | sphere | -1923.73296 | 6 | air |  |
| 50 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 5.542E-09 | -2.80967E-14 | 7.78972E-19 | -1.775E-23 |
| 15 | 0 | -1.09228E-08 | -3.64285E-13 | 1.42762E-17 | -3.62739E-22 |
| 22 | 0 | 2.25626E-08 | -1.54524E-13 | 1.64766E-17 | 1.64885E-21 |
| 30 | 0 | 3.79428E-08 | 1.63017E-12 | 6.84667E-17 | -1.15849E-21 |
| 36 | 0 | -1.46106E-07 | -5.02919E-12 | -2.70461E-16 | -1.86877E-20 |
| 39 | 0 | -1.59225E-07 | 8.44367E-12 | 1.20649E-16 | -1.73041E-20 |
| 43 | 0 | 2.04302E-07 | -4.22928E-12 | 8.24463E-16 | 7.19034E-21 |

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
- Correction: the distance behind surface 14 is printed as 442.835110. In most of the other lenses
  the light goes on 20 or 30 mm further here than it came, and with 472.835110 magnification and
  image are exactly as printed.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow arc of
  20 x 3 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
