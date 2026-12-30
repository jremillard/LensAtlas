# Projection system with a convex mirror in front, 17 lenses, f/2.4

- lens: US10466578B2/example-4
- source: US10466578B2
- example: Example 4, in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 72.85
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle projector lens by Fujifilm from the patent "Projection optical system and projection
display device". A convex aspheric mirror nearest the screen turns the light back into 17 lenses,
which make a real image inside and then a second one on the display. The half field angle is 72.85
degrees. 5 surfaces are aspheric. All surfaces share one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 77.4137 from surface 1.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Fields, object height in mm as (x, y): (0, 83.6), (0, 168), (0, 250.9).
- Image: the display, at the last thickness behind the last surface.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 19.7173 | -7.983 | mirror |  |
| 2 | even asphere | -40.9716 | -1.1382 | 1.58313 / 59.38 |  |
| 3 | even asphere | -9.3012 | -5.8372 | air |  |
| 4 | sphere | 4.2473 | -2.5147 | 1.89286 / 20.36 |  |
| 5 | sphere | 7.4152 | -0.1186 | air |  |
| 6 | sphere | -42.8143 | -2.2778 | 1.89286 / 20.36 |  |
| 7 | sphere | 8.5893 | -0.1189 | air |  |
| 8 | sphere | -18.8217 | -3.0254 | 1.6516 / 58.55 |  |
| 9 | sphere | 5.8865 | -0.5955 | 1.84666 / 23.78 |  |
| 10 | sphere | -6.5705 | -3.8415 | 1.53775 / 74.70 |  |
| 11 | sphere | 8.7206 | -0.5438 | air |  |
| 12 | even asphere | 17.8497 | -2.0647 | 1.58313 / 59.38 |  |
| 13 | even asphere | 5.1432 | -0.1473 | air |  |
| 14 | sphere | -8.7379 | -3.5573 | 1.804 / 46.58 |  |
| 15 | sphere | -24.3936 | -7.6052 | air |  |
| 16 | sphere | 11.7304 | -0.595 | 1.8 / 29.84 |  |
| 17 | sphere | -10.6061 | -1.0493 | air |  |
| 18 | sphere | -20.7834 | -2.8765 | 1.80518 / 25.42 |  |
| 19 | sphere | 9.1426 | -7.1626 | air |  |
| 20 | sphere | -8.4063 | -3.9094 | 1.71299 / 53.87 |  |
| 21 | sphere | 7.2536 | -0.5958 | 1.84666 / 23.78 |  |
| 22 | sphere | 21.6581 | -0.1186 | air |  |
| 23 | sphere | -5.5623 | -1.7736 | 1.80518 / 25.42 |  |
| 24 | sphere | -2.8802 | -1.8497 | air |  |
| 25 | sphere | infinity | -2.1981 | air | stop |
| 26 | sphere | 2.5954 | -0.601 | 1.59551 / 39.24 |  |
| 27 | sphere | -13.3039 | -2.4164 | 1.497 / 81.61 |  |
| 28 | sphere | 4.7773 | -0.1515 | air |  |
| 29 | sphere | 37.4835 | -2.356 | 1.497 / 81.61 |  |
| 30 | sphere | 6.1106 | -0.1186 | air |  |
| 31 | sphere | -25.6485 | -1.8049 | 1.65844 / 50.88 |  |
| 32 | sphere | 19.0039 | -2.3854 | air |  |
| 33 | sphere | infinity | -11.0166 | 1.63854 / 55.38 | plane plate |
| 34 | sphere | infinity | -3.28 | air |  |
| 35 | sphere | infinity | -0.655 | 1.51633 / 64.14 | plane plate |
| 36 | sphere | infinity | -3.86261e-05 | air |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.7407804572 | -3.954111196549E-03 | 1.104760798732E-03 | 5.906716535808E-05 | -4.523853620089E-05 | 1.44652404151E-06 | 8.022042059205E-07 | -5.935954723455E-08 | -7.357336786216E-09 | 8.361896347412E-10 | 3.286947041775E-11 | -6.245187793416E-12 | -2.274507336361E-14 | 2.634860406576E-14 | -4.166540347063E-16 | -5.935737320698E-17 | 1.658515558774E-18 | 5.559912798904E-20 | -2.010560883813E-21 |
| 2 | 64.9113587876 | 7.83413972073E-02 | -1.418443989809E-01 | 7.330836121137E-02 | -4.358820945654E-03 | -1.137233023413E-02 | 3.825873880664E-03 | 6.134846136569E-04 | -5.46308131349E-04 | 3.715767069055E-05 | 3.526431239469E-05 | -6.621812784103E-06 | -1.02282325241E-06 | 3.540332936903E-07 | 3.320039086225E-09 | -8.642929837558E-09 | 4.639186187888E-10 | 8.172315615454E-11 | -7.295616964994E-12 |
| 3 | 1.0931206561 | 6.679871842875E-05 | -4.215209721566E-02 | 1.696239038232E-02 | 5.709095702911E-03 | -4.715706855226E-03 | 3.472439694971E-04 | 4.037179044984E-04 | -7.593518591382E-05 | -2.155092877919E-05 | 6.237350171478E-06 | 6.516139330919E-07 | -2.782433373363E-07 | -1.115767346556E-08 | 7.415517240424E-09 | 7.807451652548E-11 | -1.07660720625E-10 | -6.125316073998E-14 | 6.644683083853E-13 |
| 12 | 0 | -5.011176439366E-03 | -6.213759850542E-03 | -1.680762023462E-03 | 3.895361432686E-03 | -6.4197823765E-04 | -8.078785486065E-04 | 2.778624259855E-04 | 7.995960268603E-05 | -4.38262602973E-05 | -2.722459148703E-06 | 3.523222026288E-06 | -1.171710925451E-07 | -1.555660168374E-07 | 1.328962113959E-08 | 3.590070265306E-09 | -4.242378584183E-10 | -3.387940724366E-11 | 4.766172417557E-12 |
| 13 | 0 | 2.990121990373E-03 | -1.726187951844E-02 | -7.12856227539E-04 | 3.565089264206E-03 | -1.75198788135E-04 | -6.822050195816E-04 | 6.702878185372E-05 | 1.046015286267E-04 | -1.860172210602E-05 | -8.696311911985E-06 | 2.221078046474E-06 | 3.475866834157E-07 | -1.307643467434E-07 | -3.655832904917E-09 | 3.794385496976E-09 | -1.481097791155E-10 | -4.351524808198E-11 | 3.442120342905E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 11 |
| image | distance of the paraxial image from surface 32, with the glass plates counted as air (thickness divided by index) |  | 12.82 | mm | 0.02 | printed | Table 11, Bf |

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
