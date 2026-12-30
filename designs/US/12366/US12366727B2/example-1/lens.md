# Zoom camera lens with two sliding freeform lenses, 7 elements, 4.5 to 8.5 mm

- lens: US12366727B2/example-1
- source: US12366727B2
- example: numerical example 1, tables 1 to 4
- type: zoom lens
- elements: 7
- surfaces: even asphere, freeform XY polynomial, decentered
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 8.493, 7.00, 6.00, 4.509
- f_number: not given
- half_field_deg: 24.9 to 41.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for a phone by Sony, from the patent "Lens system, and a method and computer program
product for controlling the lens system". The two front lenses are thin freeform plates, XY
polynomials up to order 10. They slide in opposite directions across the axis. This changes their
power, as in a lens pair of Alvarez. The other five lenses move along the axis and keep the picture
sharp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 9, diameter 2.0.
- Fields, field angle in deg as (x, y): (0, 0), (20.36, 15.55), (20.36, -15.55).
- Wavelengths: 0.5461 um. The main one is 0.5461 um.
- Image: surface 22, plane.

| position | focal length (mm) | d9 | d21 | y1 | y5 |
|---|---|---|---|---|---|
| 1 | 8.493 | -0.2000 | 2.0467 | 2.2779 | -2.2659 |
| 2 | 7.00 | 0.2849 | 1.5617 | 0.5934 | -0.7893 |
| 3 | 6.00 | 0.6773 | 1.1694 | -0.3314 | 0.0668 |
| 4 | 4.509 | 1.2166 | 0.6300 | -1.7703 | 1.8093 |

The spaces d and the shifts y change with the zoom. Their numbers are those of the rows in the table below.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | 30.1902 | 0.4000 | 1.5366 / 35.775 | freeform lens A, surface 1 in the patent |
| 3 | XY polynomial | 37.5703 | 0 | air | freeform lens A, surface 2 in the patent |
| 4 | coordinate break |  | 0.4400 |  |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | 30.1902 | 0.4000 | 1.5366 / 35.775 | freeform lens B, surface 3 in the patent |
| 7 | XY polynomial | 37.5703 | 0 | air | freeform lens B, surface 4 in the patent |
| 8 | coordinate break |  | 0.3500 |  |  |
| 9 | sphere | infinity | d9 | air | stop, surface 5 in the patent |
| 10 | even asphere | 1.7908 | 0.9079 | 1.5366 / 35.775 | surface 6 in the patent |
| 11 | even asphere | -16.0361 | 0.0315 | air | surface 7 in the patent |
| 12 | even asphere | -7.1796 | 0.2500 | 1.6890 / 11.168 | surface 8 in the patent |
| 13 | even asphere | -22.6327 | 1.6229 | air | surface 9 in the patent |
| 14 | even asphere | -3.4720 | 0.2500 | 1.5455 / 36.128 | surface 10 in the patent |
| 15 | even asphere | -6.7348 | 0.5533 | air | surface 11 in the patent |
| 16 | even asphere | 9.2975 | 0.2898 | 1.6890 / 11.168 | surface 12 in the patent |
| 17 | even asphere | -43.0186 | 0.1 | air | surface 13 in the patent |
| 18 | even asphere | 5.2927 | 0.3400 | 1.5455 / 36.128 | surface 14 in the patent |
| 19 | even asphere | 1.3560 | 0.1080 | air | surface 15 in the patent |
| 20 | sphere | infinity | 0.1100 | 1.512 / 56.90 | glass plate, surface 16 in the patent |
| 21 | sphere | infinity | d21 | air | glass plate, surface 17 in the patent |
| 22 | sphere | infinity |  |  | image, surface 18 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | -3.441286 | 0.519801E-01 | -0.382580E-01 | 0.802490E-03 | -0.147652E-02 | -0.103311E-01 | 0 | 0 | 0 | 0 |
| 11 | 12.000000 | -0.934664E-01 | 0.674646E-01 | -0.638920E-01 | -0.325039E-01 | 0.536855E-01 | -0.178718E-01 | 0 | 0 | 0 |
| 12 | -12.000000 | 0.853127E-01 | 0.503846E-01 | 0.593605E-01 | -0.227072E+00 | 0.216321E+00 | -0.855683E-01 | 0.120380E-01 | 0 | 0 |
| 13 | 12.000000 | 0.159637E+00 | 0.533841E-01 | -0.505869E-01 | 0.120291E+00 | -0.180841E+00 | 0.136458E+00 | -0.401607E-01 | 0 | 0 |
| 14 | 4.579410 | 0.753045E-01 | -0.164055E+00 | 0.339816E+00 | -0.355302E+00 | 0.174853E+00 | -0.380376E-01 | 0.243692E-02 | 0 | 0 |
| 15 | 12.000000 | -0.693926E-01 | 0.177617E+00 | -0.100720E+00 | 0.884713E-03 | 0.157767E-01 | -0.477343E-02 | 0.423617E-03 | 0 | 0 |
| 16 | -11.999974 | -0.427522E+00 | 0.594476E+00 | -0.451452E+00 | 0.173696E+00 | -0.302874E-01 | 0.393338E-02 | -0.298685E-02 | 0.113670E-02 | -0.133579E-03 |
| 17 | -12.000000 | -0.245733E+00 | 0.304054E+00 | -0.213174E+00 | 0.756454E-01 | -0.131310E-01 | 0.121424E-02 | -0.287590E-03 | 0.813237E-04 | -0.754212E-05 |
| 18 | -12.000000 | -0.302765E+00 | 0.184441E+00 | -0.673866E-01 | 0.175947E-01 | -0.347101E-02 | 0.482965E-03 | -0.412945E-04 | 0.181182E-05 | -0.304841E-07 |
| 19 | -12.000000 | -0.155546E+00 | 0.751644E-01 | -0.193035E-01 | 0.269275E-02 | -0.235786E-03 | 0.200340E-04 | -0.192075E-05 | 0.115526E-06 | -0.293438E-08 |

| term | surface 2 | surface 3 | surface 6 | surface 7 |
|---|---|---|---|---|
| K | -1.2000E+01 | -1.2000E+01 | -1.2000E+01 | -1.2000E+01 |
| x^0 y^1 | 1.3598E-01 | 1.6985E-01 | -1.3598E-01 | -1.6985E-01 |
| x^2 y^0 | -2.2494E-02 | 5.4838E-03 | -2.2494E-02 | 5.4838E-03 |
| x^0 y^2 | -3.1858E-02 | -4.6824E-03 | -3.1858E-02 | -4.6824E-03 |
| x^2 y^1 | -7.7573E-02 | -8.2684E-02 | 7.7573E-02 | 8.2684E-02 |
| x^0 y^3 | -3.4080E-02 | -3.5518E-02 | 3.4080E-02 | 3.5518E-02 |
| x^4 y^0 | -6.0225E-03 | -7.9245E-03 | -6.0225E-03 | -7.9245E-03 |
| x^2 y^2 | -4.4682E-03 | -3.8540E-03 | -4.4682E-03 | -3.8540E-03 |
| x^0 y^4 | 2.3451E-04 | 7.3286E-04 | 2.3451E-04 | 7.3286E-04 |
| x^4 y^1 | 5.7906E-03 | 6.5424E-03 | -5.7906E-03 | -6.5424E-03 |
| x^2 y^3 | 8.6955E-03 | 9.3084E-03 | -8.6955E-03 | -9.3084E-03 |
| x^0 y^5 | 2.5313E-03 | 2.4727E-03 | -2.5313E-03 | -2.4727E-03 |
| x^6 y^0 | 3.1306E-03 | 6.7171E-03 | 3.1306E-03 | 6.7171E-03 |
| x^4 y^2 | 1.1789E-03 | 2.1035E-03 | 1.1789E-03 | 2.1035E-03 |
| x^2 y^4 | -8.8489E-05 | 7.5842E-06 | -8.8489E-05 | 7.5842E-06 |
| x^0 y^6 | -4.9619E-05 | -1.4149E-04 | -4.9619E-05 | -1.4149E-04 |
| x^6 y^1 | -9.1373E-04 | -2.0474E-03 | 9.1373E-04 | 2.0474E-03 |
| x^4 y^3 | -3.3768E-04 | -1.3784E-04 | 3.3768E-04 | 1.3784E-04 |
| x^2 y^5 | -4.6819E-04 | -4.7083E-04 | 4.6819E-04 | 4.7083E-04 |
| x^0 y^7 | -1.2524E-04 | -1.0851E-04 | 1.2524E-04 | 1.0851E-04 |
| x^8 y^0 | -1.9777E-03 | -4.8431E-03 | -1.9777E-03 | -4.8431E-03 |
| x^6 y^2 | -6.5003E-04 | -1.6800E-03 | -6.5003E-04 | -1.6800E-03 |
| x^4 y^4 | -1.0436E-04 | -2.1644E-04 | -1.0436E-04 | -2.1644E-04 |
| x^2 y^6 | 1.7274E-05 | -1.3383E-05 | 1.7274E-05 | -1.3383E-05 |
| x^0 y^8 | -1.6951E-07 | 8.7595E-06 | -1.6951E-07 | 8.7595E-06 |
| x^8 y^1 | 1.6475E-04 | 5.5279E-04 | -1.6475E-04 | -5.5279E-04 |
| x^6 y^3 | 1.2207E-05 | 2.1562E-05 | -1.2207E-05 | -2.1562E-05 |
| x^4 y^5 | -2.4581E-06 | -3.1471E-05 | 2.4581E-06 | 3.1471E-05 |
| x^2 y^7 | 9.4841E-06 | 7.5103E-06 | -9.4841E-06 | -7.5103E-06 |
| x^0 y^9 | 2.9577E-06 | 2.1296E-06 | -2.9577E-06 | -2.1296E-06 |
| x^10 y^0 | 4.0109E-04 | 1.1223E-03 | 4.0109E-04 | 1.1223E-03 |
| x^8 y^2 | 1.8245E-04 | 5.0837E-04 | 1.8245E-04 | 5.0837E-04 |
| x^6 y^4 | 2.4652E-05 | 8.1395E-05 | 2.4652E-05 | 8.1395E-05 |
| x^4 y^6 | 3.8420E-06 | 6.8695E-06 | 3.8420E-06 | 6.8695E-06 |
| x^2 y^8 | -1.3928E-07 | 1.7583E-06 | -1.3928E-07 | 1.7583E-06 |
| x^0 y^10 | 6.4627E-08 | -2.9636E-07 | 6.4627E-08 | -2.9636E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | y1 | 0 | 0 | 0 | decenter first |
| 4 | 0 | -y1 | 0 | 0 | 0 | decenter first |
| 5 | 0 | y5 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -y5 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1 | focal length | position 1 | 8.493 | mm | 0.034 | printed | table 2 |
| f2 | focal length | position 2 | 7.00 | mm | 0.028 | printed | table 2 |
| f3 | focal length | position 3 | 6.00 | mm | 0.024 | printed | table 2 |
| f4 | focal length | position 4 | 4.509 | mm | 0.018 | printed | table 2 |
| hx1 | chief ray height at the image, x | field (20.36, 15.55), position 1 | 2.76 | mm | 0.05 | plot | read from a plot, FIG. 6A |
| hy1 | chief ray height at the image, y | field (20.36, 15.55), position 1 | 2.08 | mm | 0.05 | plot | read from a plot, FIG. 6A |
| hx4 | chief ray height at the image, x | field (34.96, 27.67), position 4 | 2.75 | mm | 0.05 | plot | read from a plot, FIG. 6B |
| hy4 | chief ray height at the image, y | field (34.96, 27.67), position 4 | 2.10 | mm | 0.05 | plot | read from a plot, FIG. 6B |
| hx4n | chief ray height at the image, x | field (34.96, -27.67), position 4 | 2.65 | mm | 0.05 | plot | read from a plot, FIG. 6B |
| hy4n | chief ray height at the image, y | field (34.96, -27.67), position 4 | -2.01 | mm | 0.05 | plot | read from a plot, FIG. 6B |
| spot | RMS radius of the spot | field (0, 0), position 1 | 0.004816 | mm | 0.001 | printed | FIG. 7A, see the notes |

## Printed but not compared

- Spot diagrams off the axis (FIG. 7): the patent does not say how much of the beam is cut off
  there. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The picture is sharp in all four positions, and the corners of the picture lie where FIG.
  6 shows them.
- The fields above belong to position 1. In position 4 FIG. 7B has the fields (34.96, 27.67) and
  (34.96, -27.67).
- The patent gives no F-number and no size of the stop. The diameter 2.0 was chosen here: it gives
  about the printed spot size on the axis in position 1. So the expected value `spot` is only a
  rough test. In position 4 the printed spot (0.005429 mm) is smaller than the one with this stop.
- The printed focal lengths follow from the tables for light close to the axis. In position 1 the
  image plane is 0.16 mm away from the point where this light meets, so a focal length worked out
  from image heights comes out up to 4% different.
- The stop lies behind the front of the next lens in position 1, so its thickness is negative there.
- Example 2 has Fringe Zernike surfaces, but the patent does not print their normalization radius.
  About 4.9 mm would fit. It is left out.
- Index: The text says that the refractive index is at the e line.
