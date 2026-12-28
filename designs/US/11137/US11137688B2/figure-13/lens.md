# Projection lens for 193 nm lithography, 23 lenses, 4x smaller in x, 4x larger in y, NA 0.9

- lens: US11137688B2/figure-13
- source: US11137688B2
- example: FIG. 13, tables 1 to 3
- type: lithography lens
- elements: 23
- surfaces: sphere, biconic with XY polynomial
- materials: fused silica
- configurations: 1
- object: finite
- numerical_aperture: 0.9 in x, 0.05625 in y
- object_field_mm: 104 x 3.25
- wavelength_um: 0.1934
- reading: AI

## Description

A lens with 23 elements of fused silica, the last one a flat plate, that images a mask onto a wafer
with ultraviolet light of 193.4 nm. By Carl Zeiss SMT, from the patent "Optical system for
transferring original structure portions of a lithography mask". The picture is four times smaller
in x and four times larger in y. 11 of the surfaces are biconic with an XY polynomial up to order
10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- The surface numbers are one less than in the patent, which counts the mask as surface 1. The
  material column gives the index at 193.4 nm. Between the lenses it is 1.0003, not 1.
- Surface: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)) + the sum of the
  coefficients times x^i y^j. Kx and Ky are 0 for all surfaces, which is the one line K in the
  table. The radius cell gives Ry and Rx. The patent numbers the coefficients: C7 is x^2 y^1, C9 x^0
  y^3, C10 x^4 y^0, C12 x^2 y^2 and so on, order by order.

## System

- Object at a distance of 40 from surface 1.
- Index in front of surface 1: 1.0003.
- Numerical aperture at the object 0.225.
- Fields, object height in mm as (x, y): (0, 0), (52, 0), (0, 1.625), (52, 1.625).
- Stop: surface 27. Its edge is a polygon, printed in table 3 of the patent, nearly an ellipse with
  half axes of 159.1 in x and 9.34 in y. The cone of a field beside the axis goes through the middle
  of the stop.
- Wavelengths: 0.1934 um. The main one is 0.1934 um.
- Image: surface 48, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | biconic with XY polynomial | y: 184.0608724, x: -184.2189411 | 32.17187772 | 1.5608 | surface 2 in the patent, SiO2 |
| 2 | sphere | -145.8539009 | 1 | 1.0003 | surface 3 in the patent |
| 3 | biconic with XY polynomial | y: 140.8894236, x: 1095.692708 | 10 | 1.5608 | surface 4 in the patent, SiO2 |
| 4 | sphere | 190.9069192 | 39.73255276 | 1.0003 | surface 5 in the patent |
| 5 | sphere | -130.6904464 | 46.69232795 | 1.5608 | surface 6 in the patent, SiO2 |
| 6 | sphere | -413.9751474 | 1 | 1.0003 | surface 7 in the patent |
| 7 | sphere | 1213.98422 | 50.69774731 | 1.5608 | surface 8 in the patent, SiO2 |
| 8 | sphere | -361.4897692 | 23.30771465 | 1.0003 | surface 9 in the patent |
| 9 | biconic with XY polynomial | y: 1604.638177, x: -2485.036185 | 54.38485689 | 1.5608 | surface 10 in the patent, SiO2 |
| 10 | sphere | -281.390086 | 85.87401513 | 1.0003 | surface 11 in the patent |
| 11 | sphere | -629.3692639 | 44.11214702 | 1.5608 | surface 12 in the patent, SiO2 |
| 12 | biconic with XY polynomial | y: -187.469574, x: -313.8110904 | 1 | 1.0003 | surface 13 in the patent |
| 13 | sphere | 241.1124912 | 68.3646769 | 1.5608 | surface 14 in the patent, SiO2 |
| 14 | sphere | 4455.828003 | 1 | 1.0003 | surface 15 in the patent |
| 15 | sphere | 146.8468242 | 17.05698866 | 1.5608 | surface 16 in the patent, SiO2 |
| 16 | sphere | 130.9990293 | 27.2549268 | 1.0003 | surface 17 in the patent |
| 17 | sphere | 198.982844 | 37.68575323 | 1.5608 | surface 18 in the patent, SiO2 |
| 18 | sphere | 95.48462035 | 62.80817611 | 1.0003 | surface 19 in the patent |
| 19 | sphere | 611.7555944 | 30 | 1.5608 | surface 20 in the patent, SiO2 |
| 20 | sphere | -1106.309165 | 41.96706992 | 1.0003 | surface 21 in the patent |
| 21 | sphere | -99.12465396 | 10 | 1.5608 | surface 22 in the patent, SiO2 |
| 22 | sphere | 160.7162415 | 48.34244249 | 1.0003 | surface 23 in the patent |
| 23 | sphere | -93.50496938 | 41.82450564 | 1.5608 | surface 24 in the patent, SiO2 |
| 24 | sphere | -198.2907363 | 1 | 1.0003 | surface 25 in the patent |
| 25 | biconic with XY polynomial | y: -134.7300227, x: -399.8807636 | 42.15372662 | 1.5608 | surface 26 in the patent, SiO2 |
| 26 | sphere | -139.9958845 | 24.15001081 | 1.0003 | surface 27 in the patent |
| 27 | sphere | infinity | 1.305978744 | 1.0003 | stop, surface 28 in the patent |
| 28 | sphere | 13333.08728 | 63.9716532 | 1.5608 | surface 29 in the patent, SiO2 |
| 29 | biconic with XY polynomial | y: -200.8170959, x: -283.5561591 | 1 | 1.0003 | surface 30 in the patent |
| 30 | sphere | 319.1030647 | 36.49332227 | 1.5608 | surface 31 in the patent, SiO2 |
| 31 | biconic with XY polynomial | y: 80.07255467, x: 324.4254019 | 18.1514746 | 1.0003 | surface 32 in the patent |
| 32 | sphere | 1072.206696 | 20 | 1.5608 | surface 33 in the patent, SiO2 |
| 33 | sphere | 270.2476873 | 23.08392254 | 1.0003 | surface 34 in the patent |
| 34 | sphere | 377.8660628 | 85.29848884 | 1.5608 | surface 35 in the patent, SiO2 |
| 35 | biconic with XY polynomial | y: -405.5481291, x: -490.1400683 | 1 | 1.0003 | surface 36 in the patent |
| 36 | sphere | 410.1300498 | 43.89442439 | 1.5608 | surface 37 in the patent, SiO2 |
| 37 | biconic with XY polynomial | y: -262.6152625, x: -1919.427962 | 1 | 1.0003 | surface 38 in the patent |
| 38 | sphere | 133.2195869 | 82.41836975 | 1.5608 | surface 39 in the patent, SiO2 |
| 39 | biconic with XY polynomial | y: 111.3102152, x: 423.4171902 | 1 | 1.0003 | surface 40 in the patent |
| 40 | sphere | 124.4326236 | 44.49595531 | 1.5608 | surface 41 in the patent, SiO2 |
| 41 | sphere | 76.44442864 | 5.253931735 | 1.0003 | surface 42 in the patent |
| 42 | biconic with XY polynomial | y: 63.22897326, x: 78.27173507 | 10 | 1.5608 | surface 43 in the patent, SiO2 |
| 43 | sphere | 55.81790317 | 10.63595003 | 1.0003 | surface 44 in the patent |
| 44 | sphere | 105.2840349 | 17.64329741 | 1.5608 | surface 45 in the patent, SiO2 |
| 45 | sphere | 318.7542011 | 2.420417081 | 1.0003 | surface 46 in the patent |
| 46 | sphere | infinity | 10 | 1.5608 | surface 47 in the patent, SiO2 |
| 47 | sphere | infinity | 4 | 1.0003 | surface 48 in the patent |
| 48 | sphere | infinity |  |  | image, the wafer |

The material column gives the index.

| term | surface 1 | surface 3 | surface 9 | surface 12 | surface 25 | surface 29 | surface 31 | surface 35 | surface 37 | surface 39 | surface 42 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^4 y^0 | 1.442245340E-08 | -8.625919190E-08 | -1.420443830E-08 | -7.965407740E-09 | -6.784483940E-08 | -8.105916480E-10 | -1.997581540E-08 | 5.861946940E-09 | -1.786167860E-09 | 3.086845120E-08 | -1.056739910E-07 |
| x^2 y^2 | -2.538304330E-07 | 2.399470320E-07 | -5.380907490E-08 | -2.928490840E-09 | -3.674076470E-08 | 2.321229930E-09 | -9.672912100E-08 | -6.551923140E-08 | 1.021556490E-07 | -4.007369900E-07 | -9.750770830E-07 |
| x^0 y^4 | -2.098650670E-06 | 4.665163190E-07 | -8.269947110E-08 | 6.893012880E-09 | -1.311664190E-07 | -1.139472610E-07 | -2.568264980E-07 | -5.490634060E-07 | 8.386118450E-07 | -1.572166300E-06 | -6.370040030E-07 |
| x^6 y^0 | -1.594661920E-13 | -2.013957090E-12 | -2.048325620E-13 | -2.777429430E-14 | 4.485875560E-13 | -4.016567740E-14 | -3.074617300E-13 | 1.452228990E-14 | 3.865657960E-13 | -2.447773140E-12 | -4.062652990E-11 |
| x^4 y^2 | 3.469645350E-11 | -2.649181810E-11 | -6.490577260E-13 | -1.190254960E-13 | 9.775546080E-13 | 2.018240790E-12 | -3.127122930E-12 | -2.039642170E-12 | 3.655710170E-12 | -2.626676030E-12 | -2.644086650E-10 |
| x^2 y^4 | -1.499991740E-11 | -1.105632850E-10 | 2.092700060E-13 | 3.965228850E-14 | 2.264229570E-13 | 5.161451480E-11 | -9.448702110E-11 | 5.495665740E-11 | -8.302565590E-11 | 3.593159600E-10 | 1.094041710E-10 |
| x^0 y^6 | 5.932072570E-10 | -7.078570330E-11 | -2.231385800E-13 | -4.613120790E-14 | -8.329698960E-10 | -1.028970770E-09 | 1.024931400E-09 | 1.076464920E-09 | -1.302367010E-09 | 3.984422100E-09 | 2.269614810E-09 |
| x^8 y^0 | 2.466814910E-16 | -1.832704910E-16 | 1.082088040E-18 | 3.129147960E-19 | -2.378207400E-17 | 3.594504920E-18 | 7.169217650E-18 | 2.674700000E-18 | -4.325216020E-18 | 1.124818510E-16 | -7.878859080E-15 |
| x^6 y^2 | -2.285915870E-15 | 1.676153510E-15 | 4.752566570E-18 | 1.427796650E-18 | -1.056164860E-16 | -4.454442860E-17 | -3.315682040E-17 | 1.301000890E-16 | -1.744550390E-16 | 6.879486860E-16 | -5.806286130E-14 |
| x^4 y^4 | -3.231536800E-14 | 7.455883230E-15 | -2.123485090E-17 | 1.507213160E-18 | 3.426739720E-15 | -2.917943820E-15 | -2.853723530E-16 | 1.882785520E-15 | -5.646061590E-16 | -2.400885750E-14 | -8.954932250E-14 |
| x^2 y^6 | 3.542411950E-14 | 1.128011710E-14 | -8.185840750E-17 | 2.930000820E-18 | 1.859452930E-13 | 3.367280800E-14 | -8.780580670E-14 | -6.572441110E-14 | 8.815760900E-14 | -8.732576650E-13 | -7.890891660E-13 |
| x^0 y^8 | -1.044154920E-14 | -3.384590760E-14 | -8.299932060E-17 | 5.353345820E-18 | 5.215372580E-14 | -6.154637560E-12 | 1.628923700E-11 | -1.480406070E-12 | 1.177965780E-12 | -5.797083400E-12 | -1.153400800E-11 |
| x^10 y^0 | 2.829760600E-20 | -1.001201830E-20 | -4.912677690E-23 | -9.135426480E-24 | -8.530450390E-22 | -7.063821560E-23 | -4.707610640E-23 | 2.442638710E-23 | 1.246450200E-23 | -1.934832820E-21 | -1.932671170E-18 |
| x^8 y^2 | 2.474828960E-19 | -1.654051530E-19 | -5.735240310E-22 | -6.125315310E-23 | -4.448562430E-21 | 5.929482340E-22 | 9.530725750E-22 | -1.014287700E-21 | 4.769190260E-21 | -1.599971860E-20 | -2.100050060E-17 |
| x^6 y^4 | 1.727921770E-18 | -8.983673910E-19 | -1.203204530E-21 | -7.418332170E-23 | -2.139021750E-19 | 7.283940210E-20 | 4.312385010E-20 | -4.763111180E-20 | 5.296097870E-20 | 5.302914580E-19 | -5.917070900E-17 |
| x^4 y^6 | 2.765582880E-17 | -1.083859890E-18 | 1.058143680E-21 | 1.953166170E-22 | -1.539390010E-17 | 7.531312960E-19 | 9.826679820E-18 | -1.576175570E-18 | 1.321229440E-18 | 4.235009350E-17 | -3.999568200E-16 |
| x^2 y^8 | 7.939791660E-17 | 1.957906150E-18 | 4.527114910E-21 | 4.368279360E-22 | -4.902014630E-16 | 5.759857590E-16 | -1.143221820E-15 | 1.006485190E-16 | -7.718265860E-17 | 3.566684060E-16 | -4.135735370E-15 |
| x^0 y^10 | 1.322307410E-16 | 9.194215650E-18 | 3.130294840E-21 | 1.865904280E-22 | -5.536394170E-15 | 3.475504800E-14 | -9.015826990E-14 | 2.186930070E-15 | -1.617799390E-15 | 1.753547670E-14 | 1.075803630E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | -0.25 |  | 0.001 | printed | text |
| my | magnification | y | -4 |  | 0.02 | printed | text |
| nax | numerical aperture at the image | x | 0.9 |  | 0.005 | printed | text |
| nay | numerical aperture at the image | y | 0.05625 |  | 0.0005 | printed | text |

## Printed but not compared

- The error of the wavefront, 0.03 wavelengths. The edge of the stop, table 3.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. It gives -0.2500 in x, -4.003 in y, and NA 0.900 and 0.0562. In the middle of the field
  most rays meet within 0.005 mm. The rays at the edge in x miss by 0.02 mm. The patent promises a
  much sharper picture. The indices are printed with four decimals only, which may be the reason.
- The patent counts 23 lenses. That includes the flat plate in front of the wafer (surfaces 46 and
  47).
- The text names "S 23" as the exit surface of lens L15. The table says S32, which fits the
  numbering.
