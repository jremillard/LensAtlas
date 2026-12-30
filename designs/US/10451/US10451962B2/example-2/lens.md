# Projection system with a convex mirror in front, 20 lenses, f/2

- lens: US10451962B2/example-2
- source: US10451962B2
- example: Example 2, in text.md
- type: projection lens
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 70.25
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle projector lens by Fujifilm from the patent "Projection optical system and projection
display device". A convex aspheric mirror nearest the screen turns the light back into 20 lenses,
which make a real image inside and then a second one on the display. A thin aspheric lens in front
of the mirror also protects it from dust. The half field angle is 70.25 degrees. 7 surfaces are
aspheric. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 131.2381 from surface 1.
- Stop: surface 33.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, object height in mm as (x, y): (0, 122), (0, 245), (0, 365.5).
- Image: the display, at the last thickness behind the last surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -12.5973 | 0.5826 | 1.53158 / 55.08 |  |
| 2 | even asphere | 10.3002 | 1.1227 | air |  |
| 3 | even asphere | 20.6008 | -1.1227 | mirror |  |
| 4 | even asphere | 10.3002 | -0.5826 | 1.53158 / 55.08 |  |
| 5 | even asphere | -12.5973 | -8.482 | air |  |
| 6 | sphere | 2.8308 | -0.9028 | 1.76182 / 26.52 |  |
| 7 | sphere | 22.2309 | -0.3111 | air |  |
| 8 | sphere | 9.2345 | -0.9526 | 1.72916 / 54.68 |  |
| 9 | sphere | 4.2962 | -0.222 | air |  |
| 10 | sphere | 38.2793 | -1.3114 | 1.89286 / 20.36 |  |
| 11 | sphere | 6.2614 | -0.0379 | air |  |
| 12 | sphere | -10.8846 | -1.6006 | 1.62041 / 60.29 |  |
| 13 | sphere | 12.1243 | -2.286 | 1.84666 / 23.78 |  |
| 14 | sphere | -6.3316 | -2.8594 | 1.497 / 81.61 |  |
| 15 | sphere | 9.6329 | -6.6699 | air |  |
| 16 | even asphere | -8.8726 | -1.0477 | 1.51007 / 56.24 |  |
| 17 | even asphere | -9.7232 | -0.2925 | air |  |
| 18 | sphere | -8.1366 | -1.5421 | 1.8 / 29.84 |  |
| 19 | sphere | -17.0449 | -0.0379 | air |  |
| 20 | sphere | -6.5692 | -1.5062 | 1.804 / 46.58 |  |
| 21 | sphere | -17.5597 | -2.8439 | air |  |
| 22 | sphere | 7.8801 | -1.8937 | 1.58913 / 61.13 |  |
| 23 | sphere | -7.997 | -1.0761 | air |  |
| 24 | sphere | 17.1158 | -0.7928 | 1.62041 / 60.29 |  |
| 25 | sphere | -11.8282 | -1.7386 | air |  |
| 26 | sphere | -36.0389 | -3.2385 | 1.801 / 34.97 |  |
| 27 | sphere | 8.3162 | -1.6403 | air |  |
| 28 | sphere | -10.0752 | -3.0966 | 1.804 / 46.58 |  |
| 29 | sphere | 7.1957 | -0.7621 | 1.84666 / 23.78 |  |
| 30 | sphere | 50.5853 | -2.0884 | air |  |
| 31 | sphere | -3.122 | -1.5241 | 1.80518 / 25.42 |  |
| 32 | sphere | -1.9104 | -1.5461 | air |  |
| 33 | sphere | infinity | -0.7621 | air | stop |
| 34 | sphere | 2.3219 | -0.2408 | 1.74077 / 27.79 |  |
| 35 | sphere | -14.6951 | -1.1385 | 1.59282 / 68.62 |  |
| 36 | sphere | 3.3344 | -0.038 | air |  |
| 37 | sphere | 21.1301 | -2.8572 | 1.497 / 81.61 |  |
| 38 | sphere | 4.1107 | -2.3419 | air |  |
| 39 | sphere | -8.7335 | -1.4768 | 1.6968 / 55.53 |  |
| 40 | sphere | 77.6921 | -2.7914 | air |  |
| 41 | sphere | infinity | -6.1528 | 1.51633 / 64.14 | plane plate |
| 42 | sphere | infinity | 0.000205664 | air |  |
| 43 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.470796195637E-03 | -1.160610470039E-04 | -4.302472130236E-05 | 4.290596958741E-06 | 2.803532851263E-07 | -6.797586395032E-08 | 2.045209605685E-09 | 4.835868219217E-10 | -3.53080970331E-11 | -1.272047131334E-12 | 1.266138336183E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | -1.040440265138E-02 | 2.958327877667E-03 | 8.216354114796E-05 | -1.150896416975E-04 | 7.259015814563E-06 | 1.692957670677E-06 | -2.044060364115E-07 | -4.806089767723E-09 | 1.542906616578E-09 | -5.564917318979E-11 | -8.018500275624E-14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 4.0000083987 | 6.734077863344E-03 | -5.312218183157E-03 | 4.602465994071E-03 | -1.244133880485E-03 | -2.07826756272E-04 | 1.419705969474E-04 | -7.703687553027E-06 | -5.794026544752E-06 | 8.253255597991E-07 | 1.051554939559E-07 | -2.607632166487E-08 | -4.936565865291E-10 | 4.043286937666E-10 | -1.087130230772E-11 | -3.13667103383E-12 | 1.643196231021E-13 | 9.736667330174E-15 | -6.700724442546E-16 |
| 4 | 0 | 0 | -1.040440265138E-02 | 2.958327877667E-03 | 8.216354114796E-05 | -1.150896416975E-04 | 7.259015814563E-06 | 1.692957670677E-06 | -2.044060364115E-07 | -4.806089767723E-09 | 1.542906616578E-09 | -5.564917318979E-11 | -8.018500275624E-14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 2.470796195637E-03 | -1.160610470039E-04 | -4.302472130236E-05 | 4.290596958741E-06 | 2.803532851263E-07 | -6.797586395032E-08 | 2.045209605685E-09 | 4.835868219217E-10 | -3.53080970331E-11 | -1.272047131334E-12 | 1.266138336183E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | 0 | -2.02754081382E-02 | 1.776862793745E-02 | -4.192547675383E-03 | 9.83182189569E-04 | 5.412981944375E-04 | -2.670742573158E-04 | -1.08095755748E-05 | 2.100624774455E-05 | -2.309186867841E-06 | -8.092776742423E-07 | 1.944168712361E-07 | 1.356902444341E-08 | -6.649206764608E-09 | 4.895403768873E-11 | 1.08707742836E-10 | -4.822142817137E-12 | -6.996945420248E-13 | 4.680956203632E-14 |
| 17 | 0 | -2.54518364796E-02 | 1.646278136071E-02 | -4.138009000136E-03 | 2.088212107977E-03 | 2.050945364064E-04 | -4.411124506263E-04 | 5.174921340278E-05 | 2.855163507582E-05 | -5.86418879777E-06 | -8.37061831333E-07 | 2.482574355451E-07 | 1.066994543065E-08 | -4.999744402902E-09 | -3.842497336361E-11 | 4.546191218383E-11 | 2.225995639076E-13 | -1.288501287656E-13 | -6.826213003213E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 5 |
| image | distance of the paraxial image from surface 40, with the glass plates counted as air (thickness divided by index) |  | 6.84 | mm | 0.02 | printed | Table 5, Bf |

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
