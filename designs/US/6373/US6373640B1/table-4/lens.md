# Camera viewfinder through the lens with erector, Fresnel field lens and diffractive surface

- lens: US6373640B1/table-4
- source: US6373640B1
- example: Table 4, FIG. 4
- type: viewfinder
- elements: 12
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 25
- wavelength_um: 0.58756
- reading: AI

## Description

The viewfinder path of a digital camera. The camera lens makes a picture in the air. A group of
small plastic lenses turns it upright again and a last lens shows it to the eye. A mirror can switch
the same lens to the sensor or show a small display to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for 587.56 nm, the first of the three wavelengths. V is formed with the two
  others.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the design
  wavelength of 0.58756 um, first order, so in radians 2π φ / 0.00058756. At another wavelength λ
  the path is φ λ / 0.58756. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 26.
- Aperture: 2.76 mm diameter at the stop.
- Half field: 25 degrees.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.689719 | 0.9 | 1.620410 / 60.32 | SK16 |
| 2 | 4.693897 | 2.055421 | air |  |
| 3 | 14.745804 | 1.827869 | 1.585469 / 30.30 | CARBO, asphere |
| 4 | -24.372269 | 0.487309 | air | asphere |
| 5 | -15.532049 | 0.75 | 1.490082 / 57.88 | ACRYL, asphere |
| 6 | 13.574436 | 17.551292 | air | asphere |
| 7 | infinity | 1.116572 | air | aperture stop |
| 8 | 10.368137 | 1.386226 | 1.490082 / 57.88 | ACRYL, asphere |
| 9 | -10.421617 | 1.014756 | air | asphere |
| 10 | -6.995714 | 0.568144 | 1.585469 / 30.30 | CARBO, asphere |
| 11 | 48.432378 | 0.300519 | air | asphere |
| 12 | 521.835363 | 2.052126 | 1.487490 / 70.40 | FK5 |
| 13 | -5.755645 | 14.448033 | air |  |
| 14 | 38.446539 | 3 | 1.490082 / 57.88 | ACRYL, asphere |
| 15 | infinity | 0 | air |  |
| 16 | infinity | 0.3 | 1.490082 / 57.88 | ACRYL |
| 17 | -11.423559 | 12.3 | air | Fresnel surface, asphere |
| 18 | 4.247583 | 1.484954 | 1.490082 / 57.88 | ACRYL, asphere |
| 19 | -152.83863 | 5.01528 | air | diffractive |
| 20 | -6.130334 | 5.00676 | 1.490082 / 57.88 | ACRYL, asphere |
| 21 | -3.136582 | 2.493145 | air | asphere |
| 22 | -2.133781 | 5.012447 | 1.490082 / 57.88 | ACRYL, asphere |
| 23 | -3.650089 | 20.996695 | air | asphere |
| 24 | 16.350316 | 2 | 1.713003 / 53.83 | LAK8 |
| 25 | -26.047378 | 19.3532 | air |  |
| 26 | infinity |  | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.021E-03 | -2.7053E-05 | 1.2836E-06 | -2.0541E-07 |
| 4 | 0 | 1.539E-03 | -9.3113E-05 | 0 | 0 |
| 5 | 0 | -1.356E-03 | 1.54E-04 | -4.7621E-06 | 1.4408E-07 |
| 6 | 0 | -3.014E-03 | 2.69E-04 | -1.0524E-05 | 1.3535E-07 |
| 8 | 0 | 7.3583E-05 | -5.8792E-06 | -5.0486E-07 | 2.3615E-07 |
| 9 | 0 | 2.384E-03 | 1.12E-04 | -1.1749E-05 | 8.4416E-07 |
| 10 | -1 | 6.391E-03 | -2.88E-04 | -2.8344E-06 | 6.7653E-07 |
| 11 | 0 | 5.022E-03 | -3.6E-04 | 6.9595E-06 | 1.6356E-07 |
| 14 | 0 | -6.65E-04 | 0 | 0 | 0 |
| 17 | 0 | -6.59E-04 | 1.74E-04 | -1.9684E-05 | 7.6335E-07 |
| 18 | 0 | -1.862E-03 | -5.034E-05 | -4.4058E-06 | -4.1117E-08 |
| 20 | 0 | -2.623E-03 | 1.438E-03 | -2.67E-04 | 2.8811E-05 |
| 21 | 0 | 6.361E-03 | 3.52E-04 | 3.7246E-05 | -7.4144E-09 |
| 22 | 0 | 1.1282E-02 | 3.69E-03 | -1.116E-03 | 2.9E-04 |
| 23 | 0 | 6.32E-04 | 2.27E-04 | -1.9536E-05 | 1.8927E-06 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 19 | -6.734E-03 | 1.66E-04 | -1.5038E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles, seen from the pupil of the eye | 0.57893 |  | 0.0145 | printed | radius of the entrance pupil divided by the radius of the exit pupil |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The magnification is the entrance pupil radius divided by the exit pupil radius, both printed. The
  patent also gives a "paraxial magnification", 0.569344, which is of another kind.
- The table is for the shortest focal length of the zoom lens.
- Surface 17 is a Fresnel surface on a flat face. The radius and the terms give the slopes.
- The table ends with an ideal lens for the eye (surface 26, 6.9 mm in front of the image). It is
  left out. The distance to the eye pupil is calculated from the entrance pupil: 12.45 + 6.9 = 19.35
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
