# Projector lens with a freeform prism, 14 lenses, f/2.5

- lens: US12270976B2/example-1
- source: US12270976B2
- example: example 1, tables 1 to 3
- type: projection lens
- elements: 15
- surfaces: even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: 2.5
- half_field_deg: not given
- numerical_aperture: 0.2
- object_field_mm: 14.516 x 9.072
- wavelength_um: 0.55
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by PANASONIC INTELLECTUAL PROPERTY
MANAGEMENT CO., LTD., from the patent "Optical system, image projection apparatus, and imaging
apparatus". First, 14 lenses make a real image in front of or inside a glass prism. The light then
goes through the prism, where it is reflected twice, and out to the screen. The two faces that it
passes and the curved mirror are XY polynomials up to order 10. The picture element lies beside the
axis. The size of the picture and its sharpness far from the axis test every coefficient.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.2.
- Fields, object height in mm as (x, y): (0, 1.3), (7.258, 1.3), (0, 5.836), (7.258, 5.836), (0,
  10.372).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 35, plane.

| position | diagonal of the picture (inch) | d14 | d22 | d24 | d33 |
|---|---|---|---|---|---|
| 1 | 150 | 64.610 | 28.480 | 5.100 | 487.825 |
| 2 | 125 | 64.275 | 28.748 | 5.167 | 354.800 |
| 3 | 100 | 64.089 | 28.759 | 5.342 | 221.500 |

The spaces d change with the size of the picture. Their numbers are those of the surface before them.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.900 | 1.5168 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 17.103 | air | surface 3 in the patent |
| 3 | even asphere | 23.960 | 11.520 | 1.6580 / 36.87 | surface 4 in the patent |
| 4 | even asphere | 173.553 | 1.250 | air | surface 5 in the patent |
| 5 | sphere | 23.721 | 1.000 | 2.0010 / 29.13 | surface 6 in the patent |
| 6 | sphere | 14.400 | 11.000 | 1.4970 / 81.61 | surface 7 in the patent |
| 7 | sphere | -32.652 | 1.400 | 2.0007 / 25.46 | surface 8 in the patent |
| 8 | sphere | -552.166 | 9.990 | air | surface 9 in the patent |
| 9 | sphere | -314.863 | 1.000 | 2.0010 / 29.13 | surface 10 in the patent |
| 10 | sphere | 34.837 | 4.100 | 1.6180 / 63.39 | surface 11 in the patent |
| 11 | sphere | -70.619 | 20.300 | air | surface 12 in the patent |
| 12 | sphere | infinity | 4.500 | air | surface 13 in the patent |
| 13 | sphere | 824.850 | 3.900 | 1.8081 / 22.76 | stop, surface 14 in the patent |
| 14 | sphere | -51.387 | d14 | air | surface 15 in the patent |
| 15 | sphere | -34.210 | 1.500 | 1.7292 / 54.67 | surface 16 in the patent |
| 16 | sphere | -159.343 | 4.100 | 1.9460 / 17.98 | surface 17 in the patent |
| 17 | sphere | -90.228 | 0.400 | air | surface 18 in the patent |
| 18 | sphere | 60.310 | 10.900 | 1.5481 / 45.82 | surface 19 in the patent |
| 19 | sphere | -119.325 | 0.300 | air | surface 20 in the patent |
| 20 | sphere | 48.869 | 14.480 | 1.4970 / 81.61 | surface 21 in the patent |
| 21 | sphere | -65.058 | 2.000 | 1.9460 / 17.98 | surface 22 in the patent |
| 22 | sphere | 123.600 | d22 | air | surface 23 in the patent |
| 23 | even asphere | 500.000 | 7.980 | 1.9229 / 20.88 | surface 24 in the patent |
| 24 | even asphere | 122.774 | d24 | air | surface 25 in the patent |
| 25 | even asphere | -1000.000 | 6.600 | 1.6104 / 57.93 | surface 26 in the patent |
| 26 | even asphere | -179.063 | 9.370 | air | surface 27 in the patent |
| 27 | XY polynomial | 42.167 | -24.290 | 1.5400 / 59.46 | surface 28 in the patent, prism, entry |
| 28 | coordinate break |  | 0 |  |  |
| 29 | XY polynomial | -71.071 | -13.290 | mirror | surface 29 in the patent, prism, reflection |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity | 16.890 | mirror | surface 30 in the patent, prism, reflection |
| 32 | coordinate break |  | 0 |  |  |
| 33 | XY polynomial | -45.779 | d33 | air | surface 31 in the patent, prism, exit |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity |  |  | image, the screen, surface 32 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | -4.7022E-01 | 4.3156E-07 | -5.1790E-09 | 4.0662E-12 | -1.1328E-13 | -1.9395E-16 | 1.5368E-18 | -6.2522E-21 | 0 |
| 4 | 0 | 7.3808E-06 | -1.3725E-08 | -7.4657E-11 | 1.3068E-13 | -3.0128E-16 | -5.4151E-18 | 1.3216E-20 | 0 |
| 23 | 0 | 1.4192E-05 | -1.5026E-08 | 1.6139E-11 | -1.0561E-14 | 1.7798E-18 | 1.9731E-21 | 8.6819E-25 | 0 |
| 24 | -2.1757E+01 | 3.1323E-06 | -5.2708E-09 | 3.3919E-12 | 3.1707E-15 | -6.7312E-18 | 7.3714E-21 | 1.0655E-24 | 0 |
| 25 | 0 | -8.7753E-08 | 1.1703E-09 | 3.4219E-12 | 3.2899E-15 | -4.5968E-19 | -4.9760E-22 | 2.9521E-24 | -9.4296E-28 |
| 26 | 0 | 3.3126E-07 | 1.6620E-09 | 4.5501E-13 | -2.9197E-16 | 3.9051E-18 | 2.3443E-21 | -6.6118E-25 | -6.8668E-27 |

| term | surface 27 | surface 29 | surface 33 |
|---|---|---|---|
| K | 0 | -5.9100E-01 | 0 |
| x^2 y^0 | -2.3227E-02 | 3.4910E-03 | 8.0921E-04 |
| x^0 y^2 | -1.6757E-02 | 1.6171E-02 | -3.0578E-04 |
| x^2 y^1 | -2.7436E-04 | -1.5445E-05 | -3.7987E-05 |
| x^0 y^3 | 2.2761E-04 | -2.0314E-04 | -6.6502E-05 |
| x^4 y^0 | 6.1467E-05 | -8.2937E-07 | 2.1514E-08 |
| x^2 y^2 | 1.4486E-05 | -3.9486E-06 | -1.6068E-06 |
| x^0 y^4 | 8.3263E-06 | 3.2574E-06 | -9.0398E-07 |
| x^4 y^1 | 3.0473E-06 | -6.1856E-11 | -7.8296E-09 |
| x^2 y^3 | -1.8257E-06 | 4.8268E-08 | 1.4669E-08 |
| x^0 y^5 | -3.9293E-07 | -2.1878E-08 | -2.6332E-08 |
| x^6 y^0 | -2.4088E-07 | -4.4056E-09 | -1.6914E-10 |
| x^4 y^2 | -3.1905E-07 | 1.9652E-09 | -2.8604E-10 |
| x^2 y^4 | -1.0764E-07 | 2.9257E-10 | -4.0405E-10 |
| x^0 y^6 | -2.0078E-08 | -1.4417E-11 | 9.4215E-10 |
| x^6 y^1 | -1.4528E-08 | 5.8376E-11 | -2.0978E-11 |
| x^4 y^3 | -2.2985E-08 | -6.1511E-11 | -8.0067E-11 |
| x^2 y^5 | 5.7129E-09 | 1.3020E-12 |  |
| x^0 y^7 | 9.2513E-10 | 6.4071E-13 |  |
| x^8 y^0 | 2.3020E-10 | -4.3711E-12 |  |
| x^6 y^2 | -3.6799E-10 | 1.9493E-13 |  |
| x^4 y^4 | -7.1765E-10 | 9.6946E-13 |  |
| x^2 y^6 | 1.5466E-10 | -3.6367E-13 |  |
| x^0 y^8 | 6.8585E-12 | 1.4978E-15 |  |
| x^8 y^1 | -8.8683E-13 | 1.0353E-13 |  |
| x^6 y^3 | -1.0835E-12 | 2.3213E-14 |  |
| x^4 y^5 | 2.0774E-13 | -9.0412E-15 |  |
| x^2 y^7 | -8.8748E-14 | 4.4286E-15 |  |
| x^0 y^9 | -1.1771E-14 | -2.1709E-17 |  |
| x^10 y^0 | 1.7731E-14 | -7.6362E-15 |  |
| x^8 y^2 | -9.1400E-14 | 1.4007E-15 |  |
| x^6 y^4 | 7.6790E-14 | -5.4798E-16 |  |
| x^4 y^6 | -3.4014E-14 | 6.5204E-17 |  |
| x^2 y^8 | 4.7637E-15 | -1.5416E-17 |  |
| x^0 y^10 | 4.4601E-18 | -3.1192E-20 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 28 | 0 | -77.380 | 23.450 | 0 | 0 | decenter first |
| 30 | 0 | 97.513 | -23.450 | 0 | 0 | decenter first |
| 32 | 0 | 11.530 | -36.600 | 0 | 0 | decenter first |
| 34 | 0 | -376.653 | 36.600 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | half of the width of the picture: distance in x on the screen between the chief rays of two object points | object points (0, 1.3) and (7.258, 1.3), position 1 | 1615 | mm | 32 | printed | table 1: a picture of 150 inches, with the shape of the picture element |

## Printed but not compared

- Tables of angles, sags and optical paths in the prism: not compared. See [text.md](../text.md).
- Plots of the aberrations: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The picture is sharp on the screen in all three positions. Its width agrees with the
  printed diagonal within 1%.
- The table of the patent gives shifts and tilts of each surface relative to the one before. A
  positive angle there turns the axis towards +y, so the signs of the tilts are reversed here.
- The y shift of surface 1 in the patent places the picture element beside the axis. The light goes
  through the prism only if the element lies on the side given here.
- The F-number is taken as that at the picture element: the numerical aperture there is 1/(2 F).
- The indices at the d line are used here. The patent also gives those at 550 nm.
- US12504680B2 has the same lens as its example 5.
- Example 2 of the patent is left out: with the printed numbers the light does not get through the
  last surface.
