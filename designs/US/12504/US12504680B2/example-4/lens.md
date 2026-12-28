# Projector lens with a freeform prism, 10 lenses, f/2

- lens: US12504680B2/example-4
- source: US12504680B2
- example: example 4, tables 13 to 16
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
| 3 | even asphere | 17.176 | 9.324 | 1.51132 / 56.47 | surface 4 in the patent |
| 4 | even asphere | -51.764 | 3.184 | air | surface 5 in the patent |
| 5 | sphere | 15.978 | 7.422 | 1.48897 / 70.44 | surface 6 in the patent |
| 6 | sphere | -17.759 | 1.000 | 1.81184 / 25.46 | surface 7 in the patent |
| 7 | sphere | 9.030 | 6.991 | 1.59625 / 35.31 | surface 8 in the patent |
| 8 | sphere | 72.383 | 5.536 | air | surface 9 in the patent |
| 9 | sphere | infinity | 0.332 | air | stop, surface 10 in the patent |
| 10 | sphere | -313.589 | 5.046 | 1.81554 / 22.76 | surface 11 in the patent |
| 11 | sphere | -9.242 | 1.000 | 1.73517 / 32.23 | surface 12 in the patent |
| 12 | sphere | -51.104 | 23.948 | air | surface 13 in the patent |
| 13 | sphere | -13.804 | 1.000 | 1.73201 / 54.67 | surface 14 in the patent |
| 14 | sphere | -28.927 | 1.831 | air | surface 15 in the patent |
| 15 | sphere | 36.886 | 10.295 | 1.58446 / 40.89 | surface 16 in the patent |
| 16 | sphere | -232.997 | 2.188 | air | surface 17 in the patent |
| 17 | sphere | 29.993 | 14.346 | 1.57013 / 42.84 | surface 18 in the patent |
| 18 | sphere | -50.152 | 1.500 | 1.87876 / 20.02 | surface 19 in the patent |
| 19 | sphere | 77.826 | 11.840 | air | surface 20 in the patent |
| 20 | XY polynomial | -26.093 | 25.000 | 1.51132 / 56.47 | surface 21 in the patent, prism, entry |
| 21 | XY polynomial | -21.829 | -24.647 | mirror | surface 22 in the patent, prism, reflection |
| 22 | XY polynomial | 19.250 | -620.000 | air | surface 23 in the patent, prism, exit |
| 23 | sphere | infinity |  |  | image, the screen, surface 24 in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -7.1800E-06 | 3.1600E-09 | -2.9600E-13 | -5.4200E-14 |
| 4 | 0 | 2.6300E-05 | 4.6100E-09 | -1.1200E-11 | -8.8400E-14 |

| term | surface 20 | surface 21 | surface 22 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^0 y^3 | 2.8362E-05 | 5.0231E-04 | -1.8745E-05 |
| x^4 y^0 | 2.2789E-04 | 1.4604E-05 | -3.0913E-05 |
| x^2 y^2 | 4.2407E-04 | 5.0069E-05 | -4.6641E-05 |
| x^0 y^4 | 3.7034E-04 | 2.3844E-04 | -5.3125E-05 |
| x^2 y^3 | 8.6531E-06 | 2.0616E-06 | 2.5886E-06 |
| x^0 y^5 | 4.6791E-05 | 3.7455E-05 | 1.2021E-05 |
| x^6 y^0 | -9.7438E-07 | 8.8760E-08 | 3.3999E-07 |
| x^4 y^2 | -2.5262E-06 | 2.6293E-07 | 8.0930E-07 |
| x^2 y^4 | -1.2817E-06 | -5.0293E-07 | -9.1833E-09 |
| x^0 y^6 | 4.7855E-06 | 3.2121E-06 | -1.5003E-06 |
| x^4 y^3 | -6.6709E-08 | -9.7742E-10 | -1.8883E-08 |
| x^2 y^5 | -2.8204E-08 | -1.3894E-07 | 1.0055E-07 |
| x^0 y^7 | 3.1652E-07 | 1.3426E-07 | 1.1367E-07 |
| x^8 y^0 | 2.5615E-09 | -3.3241E-10 | -1.4181E-09 |
| x^6 y^2 | 8.6199E-09 | -2.0208E-09 | -5.1559E-09 |
| x^4 y^4 | 7.7244E-09 | 6.7638E-10 | -7.5249E-09 |
| x^2 y^6 | -1.9888E-09 | -8.5595E-09 | -1.4363E-08 |
| x^0 y^8 | 9.5195E-09 | 2.1672E-09 | -3.9605E-09 |
| x^6 y^3 | 2.4894E-10 | -1.4612E-11 | 3.0292E-10 |
| x^4 y^5 | 1.2684E-10 | 3.3980E-10 | 4.7743E-10 |
| x^2 y^7 | -4.5770E-10 | -3.9301E-11 | 6.9677E-10 |
| x^10 y^0 | -2.1267E-12 | 7.4942E-13 | 2.3516E-12 |
| x^8 y^2 | -1.1891E-11 | 5.1275E-12 | 1.0498E-11 |
| x^6 y^4 | -2.5766E-12 | 8.0651E-12 | -2.2089E-12 |
| x^4 y^6 | -1.4237E-11 | 1.8181E-11 | 1.1044E-12 |
| x^2 y^8 | -1.5294E-11 | 7.9595E-12 | -1.0182E-11 |
| x^0 y^10 | -4.1384E-12 | 3.2889E-13 | 2.7310E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| w | half of the width of the picture: distance in x on the screen between the chief rays of two object points | object points (0, 1) and (5.294, 1) | 1096 | mm | 22 | printed | table 13: a picture of 99 inches, with the shape of the picture element |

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
- The term of Y**7 of surface 23 is printed "1.13676-07" in the text of the patent office, read as
  1.1367E-07.
