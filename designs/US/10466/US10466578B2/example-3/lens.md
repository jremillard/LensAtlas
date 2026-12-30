# Projection system with a convex mirror in front, 17 lenses, f/2.4

- lens: US10466578B2/example-3
- source: US10466578B2
- example: Example 3, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 69.6
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle projector lens by Fujifilm from the patent "Projection optical system and projection
display device". A convex aspheric mirror nearest the screen turns the light back into 17 lenses,
which make a real image inside and then a second one on the display. The half field angle is 69.6
degrees. 5 surfaces are aspheric. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 78.8477 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, object height in mm as (x, y): (0, 70.7), (0, 142), (0, 212).
- Image: the display, at the last thickness behind the last surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 16.867 | -5.2837 | mirror |  |
| 2 | even asphere | -30.9222 | -1.1083 | 1.58313 / 59.38 |  |
| 3 | even asphere | -4.2268 | -3.7952 | air |  |
| 4 | sphere | 3.2096 | -2.4964 | 1.80518 / 25.42 |  |
| 5 | sphere | 7.4923 | -0.0985 | air |  |
| 6 | sphere | -29.8298 | -1.7026 | 1.89286 / 20.36 |  |
| 7 | sphere | 6.9028 | -0.9736 | air |  |
| 8 | sphere | -11.7988 | -2.3626 | 1.6516 / 58.55 |  |
| 9 | sphere | 4.6934 | -0.4923 | 1.84666 / 23.78 |  |
| 10 | sphere | -5.3549 | -2.8263 | 1.497 / 81.61 |  |
| 11 | sphere | 7.5693 | -0.9253 | air |  |
| 12 | even asphere | 9.7173 | -1.6365 | 1.58313 / 59.38 |  |
| 13 | even asphere | 4.2659 | -0.4504 | air |  |
| 14 | sphere | -6.2569 | -4.0893 | 1.804 / 46.58 |  |
| 15 | sphere | -11.6497 | -4.493 | air |  |
| 16 | sphere | 3.7886 | -0.4933 | 1.51742 / 52.43 |  |
| 17 | sphere | -8.7425 | -0.9132 | air |  |
| 18 | sphere | -19.0509 | -2.3539 | 1.8061 / 40.93 |  |
| 19 | sphere | 6.7866 | -5.6993 | air |  |
| 20 | sphere | -6.4165 | -2.5675 | 1.71299 / 53.87 |  |
| 21 | sphere | 6.0587 | -0.4924 | 1.80518 / 25.42 |  |
| 22 | sphere | 27.1071 | -0.0989 | air |  |
| 23 | sphere | -3.6005 | -1.0973 | 1.80518 / 25.42 |  |
| 24 | sphere | -2.2958 | -1.788 | air |  |
| 25 | sphere | infinity | -1.3642 | air | stop |
| 26 | sphere | 2.3844 | -1.2793 | 1.58144 / 40.75 |  |
| 27 | sphere | -8.4711 | -2.0169 | 1.497 / 81.61 |  |
| 28 | sphere | 5.072 | -0.1891 | air |  |
| 29 | sphere | 56.4439 | -2.1449 | 1.497 / 81.61 |  |
| 30 | sphere | 5.5143 | -0.0981 | air |  |
| 31 | sphere | -17.1658 | -1.3477 | 1.6968 / 55.53 |  |
| 32 | sphere | 29.2382 | -1.9776 | air |  |
| 33 | sphere | infinity | -9.1168 | 1.63854 / 55.38 | plane plate |
| 34 | sphere | infinity | -2.71 | air |  |
| 35 | sphere | infinity | -0.5421 | 1.51633 / 64.14 | plane plate |
| 36 | sphere | infinity | 8.34815e-05 | air |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.7839197473 | -4.341827903599E-03 | 1.82924575584E-03 | 1.291047286874E-05 | -1.108859251771E-04 | 9.059506643476E-06 | 2.77097840672E-06 | -3.797627075358E-07 | -3.343033968177E-08 | 7.203245123049E-09 | 1.442935805614E-10 | -7.608539342743E-11 | 9.689331735534E-13 | 4.617426506421E-13 | -1.471346529729E-14 | -1.507608577485E-15 | 6.686449212043E-17 | 2.054527134787E-18 | -1.092036209438E-19 |
| 2 | 59.6821981153 | 1.448721493606E-01 | -3.070782880551E-01 | 1.983910595424E-01 | -1.649437721294E-02 | -4.938781697419E-02 | 2.217626852854E-02 | 4.051027313216E-03 | -5.107500163568E-03 | 5.098474964263E-04 | 5.317671236562E-04 | -1.346820338054E-04 | -2.460226029956E-05 | 1.152511790587E-05 | 8.326763004966E-08 | -4.548064934599E-07 | 3.218664540818E-08 | 6.973892844299E-09 | -8.035053473472E-10 |
| 3 | 0.77407854 | 7.697570427311E-02 | -1.936088027004E-01 | 7.932414977756E-02 | 6.428465945657E-02 | -6.550390327333E-02 | 7.22161367472E-03 | 1.3277833216E-02 | -4.165614362747E-03 | -1.65735033183E-03 | 8.24880154751E-04 | 1.146696454587E-04 | -8.738794303282E-05 | -4.408054060731E-06 | 5.494714354024E-06 | 6.18336068118E-08 | -1.874145465048E-07 | 1.321411156651E-10 | 2.709775444746E-09 |
| 12 | 0 | 7.923224850804E-04 | -8.190537671986E-03 | -8.802561671514E-03 | 1.083210502923E-02 | -4.358224198836E-04 | -3.730254459053E-03 | 1.093864540618E-03 | 6.116416428856E-04 | -3.076676556809E-04 | -4.066780053954E-05 | 4.003875885346E-05 | -6.335355074396E-07 | -2.784058043497E-06 | 2.528089070731E-07 | 1.000128015505E-07 | -1.359908471247E-08 | -1.46049384319E-09 | 2.42757357964E-10 |
| 13 | 0 | 3.985657349698E-03 | -1.409362867373E-02 | -3.267858713514E-03 | 3.39856499708E-03 | 1.333441075447E-03 | -1.297132822934E-03 | -3.150184250885E-04 | 4.168073200925E-04 | -1.616408750062E-05 | -6.042814559549E-05 | 1.068100965984E-05 | 4.103857547122E-06 | -1.207474988208E-06 | -1.00196876122E-07 | 5.766780300067E-08 | -1.71171080098E-09 | -1.032034687061E-09 | 9.122421200689E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 8 |
| image | distance of the paraxial image from surface 32, with the glass plates counted as air (thickness divided by index) |  | 10.61 | mm | 0.02 | printed | Table 8, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light from the screen meets the system in the order of the table. The patent counts distances
  before the mirror as negative. Here all signs of radii, distances and aspheric terms are reversed,
  so that the light starts in the positive direction, as usual.
- The patent writes KA where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The light makes a real image inside the system. A usual sign rule makes the focal length negative.
  The patent prints its absolute value.
- The table was read by an AI from the text of the patent and traced before it was taken.
