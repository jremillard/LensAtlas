# Projector lens with two freeform prisms, 3 lenses, f/2.5

- lens: US12270976B2/example-4
- source: US12270976B2
- example: example 4, tables 10 and 11
- type: projection lens
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 2.5
- half_field_deg: not given
- numerical_aperture: 0.2
- object_field_mm: 6.912 x 3.88
- wavelength_um: 0.5876
- reading: AI

## Description

A small projector lens by Panasonic, from the patent "Optical system, image projection apparatus,
and imaging apparatus". After three lenses the light goes through two prisms. In the first one it is
reflected three times, in the second one twice. All nine faces of the prisms are XY polynomials, up
to order 10. The real image between lens and screen lies inside the prisms. The size of the picture
and its sharpness test every coefficient.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 6.8804 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.2.
- Fields, object height in mm as (x, y): (0, 0), (3.456, 0), (0, 1.94), (3.456, 1.94), (0, 3.88),
  (3.456, 3.88).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 36, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | 12.287 | 3.1983 | 1.65844 / 50.85 | surface 2 in the patent |
| 3 | sphere | -25.540 | 0.6829 | air | surface 3 in the patent |
| 4 | sphere | -6.823 | 3.0615 | 1.74330 / 49.22 | surface 4 in the patent |
| 5 | sphere | -7.353 | 0.1000 | air | surface 5 in the patent |
| 6 | sphere | -9.625 | 1.2040 | 1.78472 / 25.72 | surface 6 in the patent |
| 7 | sphere | -15.319 | 1.0000 | air | surface 7 in the patent |
| 8 | sphere | infinity | 2.0000 | air | stop, surface 8 in the patent |
| 9 | XY polynomial | -20.967 | 0 | 1.60740 / 27.00 | prism 1, entry, surface 9 in the patent |
| 10 | coordinate break |  | 9.9724 |  |  |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | -43.333 | 0 | mirror | prism 1, reflection, surface 10 in the patent |
| 13 | coordinate break |  | -9.6528 |  |  |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | -908.725 | 0 | mirror | prism 1, reflection, surface 11 in the patent |
| 16 | coordinate break |  | 9.4036 |  |  |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | 7214.055 | 0 | mirror | prism 1, reflection, surface 12 in the patent |
| 19 | coordinate break |  | -11.2343 |  |  |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | -24.928 | 0 | air | prism 1, exit, surface 13 in the patent |
| 22 | coordinate break |  | -2.9874 |  |  |
| 23 | coordinate break |  | 0 |  |  |
| 24 | XY polynomial | -18.078 | 0 | 1.52996 / 55.84 | prism 2, entry, surface 14 in the patent |
| 25 | coordinate break |  | -0.6066 |  |  |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | 24.983 | 0 | mirror | prism 2, reflection, surface 15 in the patent |
| 28 | coordinate break |  | 0.6373 |  |  |
| 29 | coordinate break |  | 0 |  |  |
| 30 | XY polynomial | 1519.213 | 0 | mirror | prism 2, reflection, surface 16 in the patent |
| 31 | coordinate break |  | -18.3323 |  |  |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | 21.846 | 0 | air | prism 2, exit, surface 17 in the patent |
| 34 | coordinate break |  | -188.0167 |  |  |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | infinity |  |  | image, the screen, surface 18 in the patent |

Materials are index / Abbe number.

| term | surface 9 | surface 12 | surface 15 | surface 18 | surface 21 | surface 24 | surface 27 | surface 30 | surface 33 |
|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | -5.9097E-01 | 0 | 0 |
| x^2 y^0 | 2.5338E-03 | -6.9717E-03 | -3.4397E-02 | -9.8569E-03 | -5.8939E-03 | -7.6935E-04 | -1.1501E-02 | 2.9996E-04 | -8.9452E-03 |
| x^0 y^2 | 2.4814E-03 | -2.1609E-03 | -6.8431E-03 | -4.5919E-03 | -1.3863E-02 | -3.0660E-03 | -4.2118E-02 | -1.2990E-04 | 5.2574E-03 |
| x^2 y^1 | -5.6418E-04 | -3.5034E-05 | 8.4204E-04 | 2.1387E-04 | -9.9693E-04 | -8.7147E-04 | 2.7320E-04 | 4.5103E-06 | 3.2038E-04 |
| x^0 y^3 | -5.3139E-04 | -9.6788E-06 | 3.0342E-04 | 2.0417E-04 | 1.3063E-04 | 1.2088E-03 | 1.2022E-03 | 1.6014E-07 | 7.3028E-04 |
| x^4 y^0 | 4.5446E-05 | 6.0747E-06 | 4.9247E-05 | -6.9069E-06 | 9.0172E-05 | 1.3722E-04 | -2.3434E-05 | -2.5299E-07 | 1.0301E-05 |
| x^2 y^2 | 8.0617E-05 | 6.4227E-06 | -4.8427E-05 | -5.4022E-05 | -1.1676E-04 | 1.0989E-04 | -2.7715E-06 | 5.7076E-08 | 2.0908E-05 |
| x^0 y^4 | 2.6995E-05 | 3.2537E-06 | -3.9760E-06 | -1.2158E-05 | -2.2299E-05 | -1.4668E-05 | -4.6472E-05 | 5.6311E-09 | -7.9317E-06 |
| x^4 y^1 |  | 3.3419E-07 | 8.8527E-06 | -1.0934E-06 | 8.1899E-07 | 7.9340E-06 | 5.6118E-07 | -2.9059E-09 | -4.2231E-07 |
| x^2 y^3 |  | -3.8864E-08 | -2.7391E-06 | -1.0282E-06 | -1.5047E-07 | -1.6871E-05 | 4.3914E-07 | 7.5388E-10 | -3.2760E-06 |
| x^0 y^5 |  | 2.0063E-07 | 1.7606E-07 | 3.1731E-07 | -5.7000E-07 | -5.3054E-05 | 7.5868E-07 | 1.0190E-10 | -4.1124E-06 |
| x^6 y^0 |  | 2.9985E-08 | 9.8920E-07 | 7.7224E-08 | 1.2112E-08 | -2.6215E-06 | -8.2116E-08 | -1.4470E-09 | -3.0198E-08 |
| x^4 y^2 |  | 1.3137E-07 | 1.3178E-06 | -1.0416E-07 | 1.2772E-07 | -2.2403E-06 | -2.7247E-09 | -3.8903E-11 | -5.6616E-08 |
| x^2 y^4 |  | 4.0023E-08 | -3.2412E-07 | 9.7467E-08 | -5.4180E-08 | -1.3075E-06 | 1.0701E-08 | 7.8086E-12 | 3.8337E-08 |
| x^0 y^6 |  | 3.0002E-08 | -7.0897E-08 | 1.3412E-08 | 2.8289E-08 | 3.6745E-06 | 6.6657E-10 | 1.2568E-12 | 1.0851E-06 |
| x^6 y^1 |  | -2.2842E-09 | -7.8343E-07 | -8.3529E-09 | 1.5822E-08 | -3.3455E-07 | -6.9684E-09 | -4.7661E-11 | -1.3969E-10 |
| x^4 y^3 |  | 1.1316E-08 | -1.5829E-07 | -3.2469E-08 | -2.6999E-08 | 1.0753E-07 | -3.3391E-10 | -2.9706E-13 | 1.7224E-08 |
| x^2 y^5 |  | -1.5421E-09 | -3.0587E-08 | -3.2451E-10 | 1.6082E-08 | -2.1370E-06 | 1.4605E-10 | 4.0031E-14 | 7.0880E-08 |
| x^0 y^7 |  | 2.7342E-10 | 1.0688E-08 | -1.1674E-09 | -5.8004E-11 | 3.5790E-06 | -1.5518E-10 | 1.2020E-14 | 2.1898E-08 |
| x^8 y^0 |  | -2.8114E-10 | -1.1116E-07 | -2.1359E-09 | -6.4105E-11 | 4.9160E-08 | 4.0724E-09 | 9.4222E-12 | 3.0032E-11 |
| x^6 y^2 |  | -6.2156E-10 | -1.1414E-07 | 6.6735E-10 | -9.3155E-10 | 1.4608E-07 | -9.0419E-11 | 3.9729E-13 | 1.3097E-10 |
| x^4 y^4 |  | 2.1392E-10 | 3.5203E-09 | -7.5413E-10 | 5.8419E-10 | 1.5787E-07 | -1.1214E-11 | -1.7745E-14 | 1.3780E-09 |
| x^2 y^6 |  | -3.2857E-10 | 7.6307E-09 | -8.6805E-11 | -2.0537E-09 | -1.1679E-07 | 3.2685E-12 | 4.3640E-16 | -8.5566E-10 |
| x^0 y^8 |  | 2.6756E-11 | 4.8423E-09 | 8.3085E-11 | -8.3547E-11 | 6.1289E-07 | -1.4740E-12 | -8.2874E-17 | -8.2746E-09 |
| x^8 y^1 |  | 5.1324E-11 | 1.5675E-08 | 4.5529E-11 | 2.1522E-10 | 4.9906E-09 | -8.2920E-11 | 5.8125E-14 | 3.4344E-12 |
| x^6 y^3 |  | -5.3018E-10 | 5.3280E-10 | 5.6993E-10 | -1.4204E-10 | 1.6507E-10 | 1.1340E-11 | 2.1175E-15 | -1.5743E-11 |
| x^4 y^5 |  | -4.7320E-10 | -9.0151E-10 | 1.9949E-10 | 3.9480E-10 | 3.9747E-08 | -5.4814E-13 | 1.0029E-16 | -1.3209E-11 |
| x^2 y^7 |  | -5.9996E-11 | 1.1109E-10 | 1.8005E-11 | 2.0986E-10 | 1.1914E-07 | 7.0241E-15 | 3.8595E-17 | -3.7367E-10 |
| x^0 y^9 |  | 1.6689E-11 | 4.0676E-10 | 8.5447E-12 | 2.7615E-11 | 7.0468E-09 | 2.3218E-14 | -6.4330E-18 | -1.5670E-10 |
| x^10 y^0 |  | 1.3092E-11 | 3.3086E-09 | 1.2480E-11 | -1.0892E-11 | -2.3622E-10 | 1.3008E-11 | -3.2988E-14 |  |
| x^8 y^2 |  | -8.7819E-12 | 2.1475E-09 | 1.2123E-11 | -4.1006E-11 | -1.3804E-09 | -8.2002E-12 | 3.1901E-15 |  |
| x^6 y^4 |  | -8.4586E-11 | -2.4283E-10 | 3.4647E-11 | 1.0606E-11 | -2.7567E-09 | 1.3387E-12 | -1.5553E-16 |  |
| x^4 y^6 |  | -4.8887E-11 | -3.7118E-10 | 5.7723E-12 | -1.1523E-10 | 6.2419E-09 | -1.8850E-13 | -2.9247E-17 |  |
| x^2 y^8 |  | -6.7579E-12 | -4.8846E-11 | 4.0365E-13 | -1.3529E-11 | 1.2106E-08 | 8.3387E-16 | -4.6729E-18 |  |
| x^0 y^10 |  | 8.7857E-13 | 1.0070E-11 | 4.1988E-14 | -4.7376E-12 | -4.5881E-09 | 8.2647E-16 | -2.8684E-19 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -0.980 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 0.980 | 0 | 0 | 0 | decenter first |
| 11 | 0 | -0.9803 | -25.0297 | 0 | 0 | decenter first |
| 13 | 0 | 0.9803 | 25.0297 | 0 | 0 | tilts first |
| 14 | 0 | -12.5083 | -0.4450 | 0 | 0 | decenter first |
| 16 | 0 | 12.5083 | 0.4450 | 0 | 0 | tilts first |
| 17 | 0 | -23.3907 | 24.4659 | 0 | 0 | decenter first |
| 19 | 0 | 23.3907 | -24.4659 | 0 | 0 | tilts first |
| 20 | 0 | -24.1872 | -0.2375 | 0 | 0 | decenter first |
| 22 | 0 | 24.1872 | 0.2375 | 0 | 0 | tilts first |
| 23 | 0 | -27.2329 | -0.2375 | 0 | 0 | decenter first |
| 25 | 0 | 27.2329 | 0.2375 | 0 | 0 | tilts first |
| 26 | 0 | -53.1386 | -25.8122 | 0 | 0 | decenter first |
| 28 | 0 | 53.1386 | 25.8122 | 0 | 0 | tilts first |
| 29 | 0 | -52.8304 | -15.8045 | 0 | 0 | decenter first |
| 31 | 0 | 52.8304 | 15.8045 | 0 | 0 | tilts first |
| 32 | 0 | -12.9535 | 25.6103 | 0 | 0 | decenter first |
| 34 | 0 | 12.9535 | -25.6103 | 0 | 0 | tilts first |
| 35 | 0 | -73.7791 | -30.0004 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | half of the width of the picture: distance in x on the screen between the chief rays of two object points | object points (0, 1.94) and (3.456, 1.94) | 553.7 | mm | 11 | printed | table 15: a picture of 50 inches, with the shape of the picture element |

## Printed but not compared

- Tables of angles, sags and optical paths in the prism: not compared. See [text.md](../text.md).
- Plots of the aberrations: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The whole picture is sharp on the screen: with 60 % of the aperture all spots have an RMS
  radius below 1 mm on a picture 1.1 m wide. With the full aperture the far corner has 6 mm. The
  picture is about 3% larger than 50 inches.
- The patent gives the place of every surface in the axes of the first one (table 10). A positive
  angle there turns the axis towards +y, so the signs of the tilts are reversed here. Each face of
  the prisms stands between two coordinate breaks, and the second one undoes the first.
- The picture element reaches from y = 0 to 3.88. It is the only choice for which the light gets
  through both prisms.
- The F-number is taken as that at the picture element: the numerical aperture there is 1/(2 F).
- The indices at the d line are used here. The patent also gives those at 550 nm.
- US12504680B2 has the same lens as its example 8. There the x^4 term of the second face of the
  first prism is 6.0947E-06; here it is 6.0747E-06. The picture is equally sharp with both, so it
  can't tell which one is right.
- The expected value `w` is doubtful, because of these 3 %.
- Six kinds of numbers are printed with more digits in US12504680B2 (table 29), and those are used
  here: the indices 1.65844, 1.78472 and 1.52996 (here 1.6584, 1.7847, 1.5300), the shift -0.9803
  (-0.980), and the tilts 25.0297 and 30.0004 (25.030, 30.000).
