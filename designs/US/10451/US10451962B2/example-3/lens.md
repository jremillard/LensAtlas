# Projection system with a convex mirror in front, 18 lenses, f/2

- lens: US10451962B2/example-3
- source: US10451962B2
- example: Example 3, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 69.6
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle projector lens by Fujifilm from the patent "Projection optical system and projection
display device". A convex aspheric mirror nearest the screen turns the light back into 18 lenses,
which make a real image inside and then a second one on the display. A thin aspheric lens in front
of the mirror also protects it from dust. The half field angle is 69.6 degrees. 5 surfaces are
aspheric. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 137.9404 from surface 1.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, object height in mm as (x, y): (0, 124), (0, 249), (0, 370.9).
- Image: the display, at the last thickness behind the last surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 52.9046 | 0.7345 | 1.53158 / 55.08 |  |
| 2 | even asphere | 58.4378 | 8.6312 | air |  |
| 3 | even asphere | 8.3996 | -9.7309 | mirror |  |
| 4 | sphere | 2.5172 | -2.0414 | 1.80518 / 25.42 |  |
| 5 | sphere | 3.9789 | -0.0366 | air |  |
| 6 | sphere | 22.3238 | -0.8397 | 1.89286 / 20.36 |  |
| 7 | sphere | 6.1776 | -0.0366 | air |  |
| 8 | sphere | -18.97 | -1.4034 | 1.62041 / 60.29 |  |
| 9 | sphere | 6.16 | -0.2478 | 1.84666 / 23.78 |  |
| 10 | sphere | -7.9056 | -1.6635 | 1.53775 / 74.70 |  |
| 11 | sphere | 11.3989 | -9.9597 | air |  |
| 12 | sphere | -11.7388 | -2.4062 | 1.804 / 46.58 |  |
| 13 | sphere | 150.7573 | -0.4286 | air |  |
| 14 | even asphere | -6.9219 | -1.0104 | 1.51007 / 56.24 |  |
| 15 | even asphere | -8.9816 | -0.2755 | air |  |
| 16 | sphere | -5.2799 | -2.5641 | 1.8061 / 33.27 |  |
| 17 | sphere | -9.5818 | -1.7536 | air |  |
| 18 | sphere | 194.6118 | -1.481 | 1.5168 / 64.20 |  |
| 19 | sphere | -3.0329 | -2.0162 | air |  |
| 20 | sphere | 4.7029 | -0.3305 | 1.6398 / 34.47 |  |
| 21 | sphere | -6.885 | -2.662 | air |  |
| 22 | sphere | -37.8974 | -3.1225 | 1.8 / 29.84 |  |
| 23 | sphere | 7.2652 | -0.0366 | air |  |
| 24 | sphere | -11.8273 | -2.7422 | 1.755 / 52.32 |  |
| 25 | sphere | 5.4796 | -0.2572 | 1.80518 / 25.42 |  |
| 26 | sphere | 26.139 | -2.547 | air |  |
| 27 | sphere | -3.9312 | -1.8366 | 1.80518 / 25.42 |  |
| 28 | sphere | -2.3649 | -0.9283 | air |  |
| 29 | sphere | infinity | -0.9182 | air | stop |
| 30 | sphere | 2.2004 | -0.1838 | 1.80518 / 25.42 |  |
| 31 | sphere | -33.5527 | -1.9591 | 1.59282 / 68.62 |  |
| 32 | sphere | 3.5296 | -0.0367 | air |  |
| 33 | sphere | -30.8115 | -1.0097 | 1.497 / 81.61 |  |
| 34 | sphere | 5.2033 | -3.1882 | air |  |
| 35 | sphere | -9.9948 | -0.9663 | 1.72916 / 54.68 |  |
| 36 | sphere | 45.9818 | -2.5495 | air |  |
| 37 | sphere | infinity | -5.9328 | 1.51633 / 64.14 | plane plate |
| 38 | sphere | infinity | 0.000985127 | air |  |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.369856278576E-02 | 1.892970058353E-02 | -3.061914761252E-03 | -8.697524570096E-04 | 1.62033142582E-04 | 1.786575627385E-05 | -4.110790516429E-06 | -1.473527291231E-07 | 5.449264570597E-08 | -2.199044517814E-10 | -3.636214087184E-10 | 1.025506249095E-11 | 9.645890703649E-13 | -4.248048346102E-14 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1.642664019065E-01 | -3.882307124025E-02 | -5.895992938764E-03 | 3.303111370316E-03 | -9.987011655234E-05 | -1.23954341241E-04 | 1.372646648945E-05 | 2.136097479564E-06 | -3.934839735236E-07 | -1.123919575411E-08 | 4.797089130134E-09 | -1.02383672606E-10 | -2.176076208716E-11 | 1.044520702721E-12 | 0 | 0 | 0 | 0 |
| 3 | -0.922429105 | 1.066757756046E-03 | -2.610971873815E-03 | 2.080860364351E-04 | 6.994764496907E-05 | -1.056186448718E-05 | -8.165112465005E-07 | 2.266421818595E-07 | -1.495767055442E-09 | -2.497447247531E-09 | 1.622674953013E-10 | 1.194095538507E-11 | -1.92640949332E-12 | 1.130225765186E-14 | 9.901031975832E-15 | -3.239530745303E-16 | -2.023059715859E-17 | 8.68457087909E-19 | 4.570723917466E-21 |
| 14 | 0 | -8.352655979054E-02 | 4.550302411117E-02 | -1.126945645324E-02 | -2.385737147772E-03 | 4.006699192148E-03 | -7.705879669671E-04 | -3.937293016582E-04 | 1.480559315143E-04 | 1.238334645912E-05 | -1.113622720935E-05 | 4.775998147381E-07 | 4.157413699868E-07 | -4.886798955612E-08 | -6.878462732767E-09 | 1.401610301185E-09 | 8.227735171742E-12 | -1.414116980698E-11 | 7.439602287928E-13 |
| 15 | 0 | -1.128349008621E-01 | 7.693647162399E-03 | 2.644499608579E-02 | -3.915600368834E-03 | -2.920179780272E-03 | 7.127597747036E-04 | 1.64064552041E-04 | -5.972962090658E-05 | -3.965548275413E-06 | 2.724295078371E-06 | -3.15902887541E-08 | -6.903621380142E-08 | 4.03956710446E-09 | 8.855032206056E-10 | -8.44753789149E-11 | -3.7140159735E-12 | 5.947205129268E-13 | -1.356238130318E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 8 |
| image | distance of the paraxial image from surface 36, with the glass plates counted as air (thickness divided by index) |  | 6.45 | mm | 0.02 | printed | Table 8, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light from the screen meets the system in the order of the table. The patent counts distances
  before the mirror as negative. Here all signs of radii, distances and aspheric terms are reversed,
  so that the light starts in the positive direction, as usual.
- The patent writes KA where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The light passes the front lens twice: surfaces 1 and 2 before the mirror are surfaces 5 and 4
  behind it.
- The light makes a real image inside the system. A usual sign rule makes the focal length negative.
  The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
