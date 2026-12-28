# Projector lens with a freeform prism, 28 lenses, f/2.041

- lens: US12504680B2/example-2
- source: US12504680B2
- example: example 2, tables 5 to 8
- type: projection lens
- elements: 29
- surfaces: even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 2.041
- half_field_deg: not given
- numerical_aperture: 0.245
- object_field_mm: 14.516 x 9.072
- wavelength_um: 0.55
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by PANASONIC INTELLECTUAL PROPERTY
MANAGEMENT CO., LTD., from the patent "Optical system, image projection apparatus, and imaging
apparatus". First, 28 lenses make a real image in front of or inside a glass prism. The light then
goes through the prism, where it is reflected twice, and out to the screen. The two faces that it
passes and the curved mirror are XY polynomials up to order 10. The picture element lies beside the
axis. The size of the picture and its sharpness far from the axis test every coefficient.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- The index is that at 550 nm, the Abbe number that at the d line.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.245.
- Fields, object height in mm as (x, y): (0, -1.565), (7.258, -1.565), (0, -6.101), (7.258, -6.101),
  (0, -10.637).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 65, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.202 | 1.51852 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 23.256 | air | surface 3 in the patent |
| 3 | even asphere | -948.096 | 3.401 | 1.69945 / 56.11 | surface 4 in the patent |
| 4 | even asphere | -80.612 | 0.100 | air | surface 5 in the patent |
| 5 | sphere | 44.796 | 4.459 | 1.95693 / 17.98 | surface 6 in the patent |
| 6 | sphere | -411.082 | 1.839 | air | surface 7 in the patent |
| 7 | sphere | 628.338 | 0.757 | 1.61584 / 27.04 | surface 8 in the patent |
| 8 | sphere | 264.992 | 0.272 | air | surface 9 in the patent |
| 9 | sphere | 80.827 | 3.609 | 1.64278 / 60.20 | surface 10 in the patent |
| 10 | sphere | -254.749 | 0.118 | air | surface 11 in the patent |
| 11 | sphere | 33.729 | 10.494 | 1.67483 / 65.13 | surface 12 in the patent |
| 12 | sphere | -24.707 | 0.700 | 1.73519 / 22.70 | surface 13 in the patent |
| 13 | sphere | 16.710 | 5.870 | air | surface 14 in the patent |
| 14 | sphere | infinity | 7.701 | air | stop, surface 15 in the patent |
| 15 | sphere | -16.736 | 0.700 | 1.71540 / 23.44 | surface 16 in the patent |
| 16 | sphere | 21.790 | 5.089 | 1.69944 / 56.18 | surface 17 in the patent |
| 17 | sphere | -28.551 | 0.100 | air | surface 18 in the patent |
| 18 | sphere | -34890.621 | 3.263 | 1.62088 / 63.85 | surface 19 in the patent |
| 19 | sphere | -61.961 | 33.007 | air | surface 20 in the patent |
| 20 | sphere | 92.442 | 9.915 | 1.86204 / 24.80 | surface 21 in the patent |
| 21 | sphere | -84.262 | 0.840 | air | surface 22 in the patent |
| 22 | sphere | -73.326 | 0.700 | 1.59425 / 68.37 | surface 23 in the patent |
| 23 | sphere | -1208.954 | 0.121 | air | surface 24 in the patent |
| 24 | sphere | 53.063 | 7.564 | 2.00898 / 25.46 | surface 25 in the patent |
| 25 | sphere | 170.419 | 25.766 | air | surface 26 in the patent |
| 26 | sphere | -78.231 | 0.704 | 1.43798 / 95.10 | surface 27 in the patent |
| 27 | sphere | 26.704 | 16.016 | air | surface 28 in the patent |
| 28 | even asphere | 28.451 | 10.097 | 1.80768 / 46.59 | surface 29 in the patent |
| 29 | sphere | -314.698 | 0.128 | air | surface 30 in the patent |
| 30 | sphere | 98.248 | 6.405 | 1.64278 / 60.20 | surface 31 in the patent |
| 31 | sphere | -106.344 | 0.131 | air | surface 32 in the patent |
| 32 | sphere | -695.963 | 2.528 | 2.00826 / 29.13 | surface 33 in the patent |
| 33 | even asphere | -214.531 | 0.144 | air | surface 34 in the patent |
| 34 | sphere | 25.686 | 0.700 | 1.90832 / 21.35 | surface 35 in the patent |
| 35 | sphere | 14.393 | 14.015 | 1.69812 / 59.08 | surface 36 in the patent |
| 36 | sphere | -48.463 | 0.225 | air | surface 37 in the patent |
| 37 | sphere | -44.404 | 0.700 | 1.75843 / 25.05 | surface 38 in the patent |
| 38 | sphere | 55.877 | 3.219 | air | surface 39 in the patent |
| 39 | sphere | -66.891 | 0.742 | 1.75843 / 25.05 | surface 40 in the patent |
| 40 | sphere | 35.250 | 1.890 | air | surface 41 in the patent |
| 41 | sphere | 43.691 | 5.212 | 1.64278 / 60.20 | surface 42 in the patent |
| 42 | sphere | -37.989 | 11.153 | air | surface 43 in the patent |
| 43 | sphere | 689.032 | 3.615 | 1.95693 / 17.98 | surface 44 in the patent |
| 44 | sphere | -38.665 | 11.575 | air | surface 45 in the patent |
| 45 | sphere | -36.458 | 0.700 | 1.85416 / 23.78 | surface 46 in the patent |
| 46 | sphere | -268.652 | 0.961 | air | surface 47 in the patent |
| 47 | sphere | 53.834 | 4.715 | 1.63458 / 63.77 | surface 48 in the patent |
| 48 | sphere | -189.526 | 0.221 | air | surface 49 in the patent |
| 49 | sphere | 37.841 | 6.054 | 1.69945 / 56.11 | surface 50 in the patent |
| 50 | sphere | -992.466 | 0.960 | air | surface 51 in the patent |
| 51 | sphere | -135.450 | 0.700 | 1.95693 / 17.98 | surface 52 in the patent |
| 52 | sphere | 48.146 | 0.100 | air | surface 53 in the patent |
| 53 | sphere | 36.509 | 5.544 | 1.43798 / 95.10 | surface 54 in the patent |
| 54 | sphere | 37.529 | 10.858 | air | surface 55 in the patent |
| 55 | even asphere | -400.743 | 20.887 | 2.00826 / 29.13 | surface 56 in the patent |
| 56 | even asphere | 144.830 | 10.069 | air | surface 57 in the patent |
| 57 | XY polynomial | -33.884 | -37.049 | 1.53202 / 55.84 | surface 58 in the patent, prism, entry |
| 58 | coordinate break |  | 0 |  |  |
| 59 | XY polynomial | -118.565 | -27.107 | mirror | surface 59 in the patent, prism, reflection |
| 60 | coordinate break |  | 0 |  |  |
| 61 | sphere | infinity | 39.153 | mirror | surface 60 in the patent, prism, reflection |
| 62 | coordinate break |  | 0 |  |  |
| 63 | XY polynomial | -59.858 | 231.542 | air | surface 61 in the patent, prism, exit |
| 64 | coordinate break |  | 0 |  |  |
| 65 | sphere | infinity |  |  | image, the screen, surface 62 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.8152E-07 | -5.8790E-09 | -8.3198E-12 | -7.9640E-14 | 0 | 0 | 0 |
| 4 | 0 | 5.2645E-07 | -2.3210E-09 | -1.1065E-11 | -6.6064E-14 | 0 | 0 | 0 |
| 28 | -3.2292E-01 | -1.1772E-05 | 5.1972E-09 | 1.3692E-11 | -1.3987E-15 | -1.7480E-16 | 3.3071E-19 | -2.0987E-22 |
| 33 | 0 | 2.3860E-05 | -3.6426E-08 | 7.6424E-11 | 6.4978E-14 | -3.3727E-16 | -1.0666E-18 | 2.1447E-21 |
| 55 | 0 | 2.0560E-05 | -2.1909E-08 | 2.1111E-11 | -1.1991E-14 | 4.4943E-18 | -5.8270E-22 | 1.2992E-24 |
| 56 | 0 | 4.8255E-06 | -1.4037E-08 | 2.8128E-11 | 5.3867E-15 | -5.3792E-17 | -2.8504E-20 | 1.1835E-22 |

| term | surface 57 | surface 59 | surface 63 |
|---|---|---|---|
| K | 0 | -5.9097E-01 | 0 |
| x^2 y^0 | 2.7961E-03 | 1.0045E-03 | -1.4270E-04 |
| x^0 y^2 | -1.1644E-03 | 1.7101E-02 | -3.5335E-04 |
| x^2 y^1 | -7.8284E-05 | -7.3196E-05 | -2.4025E-06 |
| x^0 y^3 | -3.0204E-04 | -2.6638E-04 | -2.5118E-05 |
| x^4 y^0 | 1.5719E-05 | -3.9465E-06 | -1.0248E-08 |
| x^2 y^2 | 4.1857E-06 | -4.8040E-06 | -5.6643E-07 |
| x^0 y^4 | -5.1505E-06 | 3.4570E-06 | -3.8464E-07 |
| x^4 y^1 | 1.5954E-06 | 1.4078E-07 | -4.5840E-09 |
| x^2 y^3 | -2.4740E-07 | 6.5439E-08 | -1.9277E-09 |
| x^0 y^5 | 4.1944E-07 | -2.5417E-08 | 1.7968E-08 |
| x^6 y^0 | -6.3945E-08 | -1.0104E-09 | -2.7795E-11 |
| x^4 y^2 | -1.6349E-07 | 1.7336E-09 | -1.0812E-10 |
| x^2 y^4 | -1.0580E-07 | 4.9318E-10 | 2.7682E-10 |
| x^0 y^6 | -2.3423E-08 | -6.7386E-12 | -6.6373E-10 |
| x^6 y^1 | -4.2696E-09 | 4.2101E-11 | 4.7772E-13 |
| x^4 y^3 | -9.6126E-09 | -1.2241E-10 | 4.6431E-13 |
| x^2 y^5 | 3.5095E-09 | 4.1969E-12 | -2.5150E-11 |
| x^0 y^7 | -5.9721E-10 | 8.9309E-13 | 4.4057E-12 |
| x^8 y^0 | 5.2742E-11 | 5.7830E-13 | 3.1815E-15 |
| x^6 y^2 | -1.6568E-11 | -1.3549E-12 | 9.3216E-14 |
| x^4 y^4 | 7.5446E-12 | 1.3605E-12 | 6.0695E-14 |
| x^2 y^6 | 2.8012E-10 | -4.8451E-13 | 1.1410E-12 |
| x^0 y^8 | 1.6563E-11 | 2.1699E-15 | 3.1560E-13 |
| x^8 y^1 |  | -1.1720E-14 | -1.0031E-15 |
| x^6 y^3 |  | 2.5714E-14 | -2.7391E-15 |
| x^4 y^5 |  | -1.8991E-15 | 4.2030E-15 |
| x^2 y^7 |  | 5.8314E-15 | -1.3066E-14 |
| x^0 y^9 |  | -3.6328E-17 | 4.2357E-15 |
| x^10 y^0 |  | 5.4930E-17 | -4.4160E-19 |
| x^8 y^2 |  | 1.3468E-17 | -1.9957E-17 |
| x^6 y^4 |  | -1.6811E-16 | -5.1964E-17 |
| x^4 y^6 |  | -2.3847E-17 | -3.8540E-16 |
| x^2 y^8 |  | -2.1977E-17 | -2.2976E-16 |
| x^0 y^10 |  | -2.8657E-20 | -3.8231E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 58 | 0 | -70.875 | 42.543 | 0 | 0 | decenter first |
| 60 | 0 | 7.632 | 2.600 | 0 | 0 | decenter first |
| 62 | 0 | 90.386 | -5.147 | 0 | 0 | decenter first |
| 64 | 0 | -84.514 | 50.005 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | half of the width of the picture: distance in x on the screen between the chief rays of two object points | object points (0, -6.101) and (7.258, -6.101) | 1185 | mm | 24 | printed | table 5: a picture of 110 inches, with the shape of the picture element |

## Printed but not compared

- Tables of angles, sags and optical paths in the prism: not compared. See [text.md](../text.md).
- Plots of the aberrations: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. All points of the picture that were traced are sharp on the screen: most spots have an RMS
  radius of a few mm at most on a picture that is more than 2 m wide.
- The table of the patent gives shifts and tilts of each surface relative to the one before. A
  positive angle there turns the axis towards +y, so the signs of the tilts are reversed here. With
  them the prism of example 1 has the shape that the table of the origins (table 4) gives.
- The y shift of surface 1 in the patent places the picture element beside the axis. The light goes
  through the prism only if the element lies on the side given here.
- The F-number is taken as that at the picture element: the numerical aperture there is 1/(2 F).
- The patent calls the index "Nd", but the numbers are those at 550 nm: the block has 1.51852, and
  N-BK7 has 1.5185 at 550 nm. The Abbe number is that at the d line.
- Table 5 prints the number 53 where the row 51 is.
