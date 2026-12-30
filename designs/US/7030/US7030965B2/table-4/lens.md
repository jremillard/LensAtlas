# Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.6

- lens: US7030965B2/table-4
- source: US7030965B2
- example: Fourth embodiment, Table (4), FIG. 10, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.6
- wavelength_um: 0.1576
- reading: AI

## Description

A lens with mirrors for making chips, by Nikon, for the light of the fluorine laser. Two parts with
two concave mirrors each keep the colors together, and a third part of lenses makes the small image.
All 18 lenses are of calcium fluoride and stand on one straight axis; 14 surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 89.750712 from surface 1.
- Stop: surface 33.
- Numerical aperture at the object 0.12.
- Field: image heights up to 21.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 487.10912 | 59.670314 | CaF2 |  |
| 2 | even asphere | -519.08376 | 1 | air |  |
| 3 | sphere | 903.03433 | 15 | CaF2 |  |
| 4 | even asphere | 1000.08801 | 242.75325 | air |  |
| 5 | sphere | -175.15215 | 13.359375 | CaF2 |  |
| 6 | sphere | -345.12145 | 4.339428 | air |  |
| 7 | sphere | -279.08379 | -4.339428 | mirror | concave mirror |
| 8 | sphere | -345.12145 | -13.359375 | CaF2 |  |
| 9 | sphere | -175.15215 | -153.071977 | air |  |
| 10 | sphere | 1708.26507 | 200.77078 | mirror | concave mirror |
| 11 | sphere | 249.41241 | 26.953146 | CaF2 |  |
| 12 | sphere | 718.70577 | 1 | air |  |
| 13 | sphere | 309.55923 | 20.466222 | CaF2 |  |
| 14 | even asphere | 307.16348 | 1 | air |  |
| 15 | sphere | 130.97653 | 54.347087 | CaF2 |  |
| 16 | even asphere | -1198.98798 | 237.403998 | air |  |
| 17 | sphere | -932.83768 | -186.980264 | mirror | concave mirror |
| 18 | sphere | 136.92807 | -10.6875 | CaF2 |  |
| 19 | sphere | 362.11962 | -9.736234 | air |  |
| 20 | sphere | 239.02716 | 9.736234 | mirror | concave mirror |
| 21 | sphere | 362.11962 | 10.6875 | CaF2 |  |
| 22 | sphere | 136.92807 | 279.61657 | air |  |
| 23 | sphere | 234.11735 | 35.444231 | CaF2 |  |
| 24 | even asphere | 166013.12617 | 19.145884 | air |  |
| 25 | sphere | 443.2934 | 39.864137 | CaF2 |  |
| 26 | even asphere | 5423.37926 | 22.505878 | air |  |
| 27 | sphere | 224.26889 | 15 | CaF2 |  |
| 28 | even asphere | 450 | 191.487329 | air |  |
| 29 | sphere | 131.47312 | 15 | CaF2 |  |
| 30 | even asphere | 73.42096 | 6.655173 | air |  |
| 31 | sphere | 107.95341 | 21.906621 | CaF2 |  |
| 32 | even asphere | -557437.6955 | 42.476569 | air |  |
| 33 | sphere | infinity | 2.832772 | air | diaphragm |
| 34 | even asphere | -431.12055 | 17.973889 | CaF2 |  |
| 35 | sphere | -118.75437 | 1 | air |  |
| 36 | sphere | 99.31449 | 15 | CaF2 |  |
| 37 | sphere | 127.78163 | 1 | air |  |
| 38 | sphere | 92.45252 | 21.852801 | CaF2 |  |
| 39 | even asphere | 118.80433 | 6.195531 | air |  |
| 40 | sphere | 198.80815 | 21.182933 | CaF2 |  |
| 41 | even asphere | -156.29012 | 1 | air |  |
| 42 | sphere | 77.69761 | 24.589309 | CaF2 |  |
| 43 | even asphere | 443.022 | 1 | air |  |
| 44 | even asphere | 133.51267 | 31.188952 | CaF2 |  |
| 45 | sphere | 17904.27963 | 6.018159 | air |  |
| 46 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.15643E-08 | 4.13258E-12 | -1.13569E-16 | 1.47898E-21 |
| 4 | 0 | 1.14732E-07 | -2.19867E-12 | 6.17602E-17 | -3.22366E-22 |
| 14 | 0 | -1.17278E-07 | 1.99688E-12 | 6.88425E-17 | -1.27291E-21 |
| 16 | 0 | 1.9146E-07 | 1.72729E-12 | -4.17938E-16 | 1.22892E-20 |
| 24 | 0 | 1.01006E-07 | -6.01731E-12 | 3.36098E-16 | -1.13255E-20 |
| 26 | 0 | -2.59409E-07 | 2.00455E-11 | -8.8651E-16 | 2.03312E-20 |
| 28 | 0 | 2.5472E-07 | -4.99612E-12 | -1.01235E-16 | 4.75827E-20 |
| 30 | 0 | -1.22986E-07 | -2.97417E-11 | -2.86999E-15 | -3.14877E-19 |
| 32 | 0 | 2.60763E-07 | 2.78223E-11 | 3.11168E-15 | 4.0914E-19 |
| 34 | 0 | -2.46966E-08 | -3.288E-12 | 1.55119E-15 | 4.81917E-20 |
| 39 | 0 | 3.63517E-07 | 6.88387E-13 | 2.63082E-15 | 4.01937E-19 |
| 41 | 0 | 1.71166E-07 | -1.10988E-11 | 9.89095E-16 | 2.3804E-19 |
| 43 | 0 | 1.30469E-07 | 1.32452E-10 | -2.4654E-14 | 4.04311E-18 |
| 44 | 0 | 7.36368E-07 | 5.54124E-11 | 1.11988E-14 | 4.98595E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 6.018159 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table names the aperture stop.
- The light makes two images on the way, near the field lenses between the three parts. The four
  mirrors have a hole or are cut off beside the axis; the table does not show this. A narrow
  rectangle of 22 x 6 mm beside the axis is used, so that no mirror shades the light in the middle.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives this greatest image height.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
