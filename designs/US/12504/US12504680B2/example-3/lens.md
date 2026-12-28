# Projector lens with a freeform prism, 10 lenses, f/2

- lens: US12504680B2/example-3
- source: US12504680B2
- example: example 3, tables 9 to 12
- type: projection lens
- elements: 11
- surfaces: even asphere, freeform XY polynomial, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 2
- half_field_deg: not given
- numerical_aperture: 0.25
- object_field_mm: 10.588 x 5.956
- wavelength_um: 0.55
- reading: AI

## Description

A lens for a projector that stands very close to the screen, by PANASONIC INTELLECTUAL PROPERTY
MANAGEMENT CO., LTD., from the patent "Optical system, image projection apparatus, and imaging
apparatus". First, 10 lenses make a real image in front of or inside a glass prism. The light then
goes through the prism, where it is reflected once, and out to the screen. The two faces that it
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
- Stop: surface 9.
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 1), (5.294, 1), (0, 3.978), (5.294, 3.978), (0, 6.956).
- Wavelengths: 0.55 um. The main one is 0.55 um.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.900 | 1.51852 / 64.20 | surface 2 in the patent, glass block |
| 2 | sphere | infinity | 12.928 | air | surface 3 in the patent |
| 3 | even asphere | 18.685 | 8.157 | 1.51805 / 64.06 | surface 4 in the patent |
| 4 | even asphere | -67.394 | 4.904 | air | surface 5 in the patent |
| 5 | sphere | 23.336 | 8.096 | 1.48897 / 70.44 | surface 6 in the patent |
| 6 | sphere | -18.588 | 1.000 | 1.81123 / 33.27 | surface 7 in the patent |
| 7 | sphere | 11.185 | 5.498 | 1.59539 / 67.00 | surface 8 in the patent |
| 8 | sphere | -106.572 | 8.679 | air | surface 9 in the patent |
| 9 | sphere | infinity | 1.012 | air | stop, surface 10 in the patent |
| 10 | sphere | -156.126 | 5.341 | 1.81184 / 25.46 | surface 11 in the patent |
| 11 | sphere | -10.815 | 1.000 | 1.74283 / 32.33 | surface 12 in the patent |
| 12 | sphere | -48.901 | 34.200 | air | surface 13 in the patent |
| 13 | sphere | -17.936 | 1.500 | 1.73201 / 54.67 | surface 14 in the patent |
| 14 | sphere | -30.729 | 1.235 | air | surface 15 in the patent |
| 15 | sphere | 31.828 | 8.487 | 1.64100 / 55.45 | surface 16 in the patent |
| 16 | sphere | 250.608 | 0.251 | air | surface 17 in the patent |
| 17 | sphere | 32.290 | 13.017 | 1.57013 / 42.84 | surface 18 in the patent |
| 18 | sphere | -58.600 | 2.000 | 1.85416 / 23.78 | surface 19 in the patent |
| 19 | sphere | 45.496 | 10.217 | air | surface 20 in the patent |
| 20 | XY polynomial | -26.769 | 23.308 | 1.51132 / 56.47 | surface 21 in the patent, prism, entry |
| 21 | XY polynomial | -22.631 | -24.332 | mirror | surface 22 in the patent, prism, reflection |
| 22 | XY polynomial | 17.334 | -774.823 | air | surface 23 in the patent, prism, exit |
| 23 | sphere | infinity |  |  | image, the screen, surface 24 in the patent |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0 | -8.0524E-06 |
| 4 | 0 | 1.7615E-05 |

| term | surface 20 | surface 21 | surface 22 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^4 y^0 | 2.1898E-04 | 1.1453E-05 | -3.1695E-05 |
| x^2 y^2 | 4.3539E-04 | 2.2767E-05 | -6.3449E-05 |
| x^0 y^4 | 2.1834E-04 | 1.1663E-05 | -3.2089E-05 |
| x^6 y^0 | -8.9338E-07 | 7.7831E-08 | 2.6821E-07 |
| x^4 y^2 | -2.6813E-06 | 2.3322E-07 | 8.1753E-07 |
| x^2 y^4 | -2.6160E-06 | 2.3692E-07 | 8.1605E-07 |
| x^0 y^6 | -9.0224E-07 | 7.3632E-08 | 2.8347E-07 |
| x^8 y^0 | 2.4383E-09 | -3.6144E-10 | -1.0157E-09 |
| x^6 y^2 | 9.7667E-09 | -1.4163E-09 | -3.9768E-09 |
| x^4 y^4 | 1.4413E-08 | -2.1863E-09 | -6.3807E-09 |
| x^2 y^6 | 9.3686E-09 | -1.4370E-09 | -4.1627E-09 |
| x^0 y^8 | 2.5492E-09 | -3.3122E-10 | -1.1501E-09 |
| x^10 y^0 | -3.0137E-12 | 8.8554E-13 | 2.0087E-12 |
| x^8 y^2 | -1.5095E-11 | 4.2879E-12 | 9.2857E-12 |
| x^6 y^4 | -2.9070E-11 | 8.8228E-12 | 1.9364E-11 |
| x^4 y^6 | -3.0155E-11 | 8.7043E-12 | 2.1961E-11 |
| x^2 y^8 | -1.4150E-11 | 4.3360E-12 | 1.0000E-11 |
| x^0 y^10 | -3.3426E-12 | 8.0983E-13 | 2.4088E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | half of the width of the picture: distance in x on the screen between the chief rays of two object points | object points (0, 1) and (5.294, 1) | 1107 | mm | 22 | printed | table 9: a picture of 100 inches, with the shape of the picture element |

## Printed but not compared

- Tables of angles, sags and optical paths in the prism: not compared. See [text.md](../text.md).
- Plots of the aberrations: see the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. All points of the picture that were traced are sharp on the screen: most spots have an RMS
  radius of a few mm at most on a picture that is more than 2 m wide.
- The y shift of surface 1 in the patent places the picture element beside the axis. The light goes
  through the prism only if the element lies on the side given here.
- The F-number is taken as that at the picture element: the numerical aperture there is 1/(2 F).
- The patent calls the index "Nd", but the numbers are those at 550 nm: the block has 1.51852, and
  N-BK7 has 1.5185 at 550 nm. The Abbe number is that at the d line.
