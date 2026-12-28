# Headset display that writes on the retina, 6 lenses and a freeform half mirror

- lens: US10175486B2/example
- source: US10175486B2
- example: example, tables 1 to 4
- type: headset eyepiece
- elements: 7
- surfaces: freeform XY polynomial, toroid with asphere, even asphere, mirror, tilted
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: AI

## Description

A display for smart glasses, by Nikon, from the patent "Optical assembly for head-mounted display
and head-mounted display". A scanning mirror turns a thin parallel beam through 12.7 deg to each
side and 21.9 deg up and down. Three lenses make an intermediate picture on a diffuser. Two more
lenses and a half mirror in front of the eye send the light into the eye as parallel beams, so the
picture lies on the retina. Four lens surfaces and the half mirror are XY polynomials up to order 8
or 10, to undo the keystone shape that the tilted mirror makes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- Toroid: in the x-z plane it is the curve z = c x² / (1 + sqrt(1 - (1+K) c² x²)) + sum of A_n x^n
  with the x radius. This curve is turned around an axis parallel to x, at the distance of the y
  radius from the vertex.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.

## System

- Object at infinity.
- Stop: surface 1, the scanning mirror.
- Entrance pupil diameter 1.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.9), (0, 21.9), (0, -10.9), (0, -21.9), (6.35,
  0), (12.7, 0), (12.7, 21.9), (12.7, -21.9).
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: virtual. The light leaves nearly parallel. There is no image plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8.00000 | air | stop, the scanning mirror |
| 2 | even asphere | 29.22450 | 3.60000 | 1.61420 / 25.59167 |  |
| 3 | even asphere | 6.82988 | 0.50000 | air |  |
| 4 | even asphere | 9.52201 | 4.64956 | 1.53113 / 55.73243 |  |
| 5 | even asphere | -11.55702 | 0.50000 | air |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0.10038 | 1.51680 | gray filter |
| 8 | sphere | infinity | 0 | air | gray filter |
| 9 | coordinate break |  | 4.24326 |  |  |
| 10 | XY polynomial | 12.66030735 | 3.60000 | 1.53113 / 55.73243 |  |
| 11 | XY polynomial | 14.97916071 | 11.83267 | air |  |
| 12 | sphere | -100.00000 | 1.65000 | 1.49080 / 63.74026 | diffuser, close to the intermediate image |
| 13 | toroid | y: -43.68784, x: 9.40251 | 6.87359 | air | toroid |
| 14 | even asphere | -61.51808 | 8.44181 | 1.61420 / 25.59167 |  |
| 15 | even asphere | 16.61681 | 0.80873 | air |  |
| 16 | XY polynomial | infinity | 11.20000 | 1.49080 / 63.74026 |  |
| 17 | XY polynomial | infinity | 24.00000 | air |  |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | mirror | the half mirror in front of the eye |
| 20 | coordinate break |  | -28 |  |  |
| 21 | sphere | infinity |  |  | the eye, exit pupil |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.48866E-04 | 3.40408E-07 | 2.09680E-07 | -5.06819E-09 | -4.11852E-10 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.31081E-03 | -7.12036E-06 | 1.71298E-08 | 1.16043E-09 | -4.81902E-11 | 0 | 0 | 0 | 0 |
| 4 | 0 | -4.43283E-04 | -7.34656E-06 | -7.12654E-08 | 9.65326E-10 | 4.74224E-11 | 0 | 0 | 0 | 0 |
| 5 | 0 | -3.85018E-05 | 1.60928E-06 | 4.68098E-10 | -2.04229E-10 | -1.58292E-11 | 0 | 0 | 0 | 0 |
| 13 | 0 | -2.87802E-03 | -2.95453E-06 | 1.41755E-05 | -5.66466E-07 | 0 | 0 | 0 | 0 | 0 |
| 14 | 0 | -4.30748E-05 | 9.98383E-07 | -4.83228E-09 | 2.04352E-11 | -3.54814E-13 | -2.96196E-15 | -3.47413E-17 | 9.15311E-20 | 5.08369E-21 |
| 15 | 0 | -5.47315E-05 | -3.49955E-07 | -7.40161E-10 | 3.24607E-12 | -1.83364E-15 | 4.31121E-17 | 2.65999E-19 | -4.45791E-22 | -5.50057E-24 |

| term | surface 10 | surface 11 | surface 16 | surface 17 | surface 19 |
|---|---|---|---|---|---|
| K | 0 | 2.37722E+00 | 0 | 0 | 0 |
| x^0 y^1 | -1.22412E-02 | -2.04538E-02 |  |  |  |
| x^2 y^0 | -4.79507E-02 | -7.68109E-02 | 3.38664E-02 | -4.54002E-02 | -6.15738E-04 |
| x^0 y^2 | 2.39493E-02 | 3.02232E-02 | 3.36434E-02 | -3.37166E-02 | -2.35402E-03 |
| x^2 y^1 | 4.90430E-03 | 6.46110E-03 | -5.58385E-04 | -1.02305E-04 | -3.08743E-05 |
| x^0 y^3 | -6.67628E-04 | -1.51376E-03 | 4.21932E-04 | 2.72980E-04 | -1.99563E-05 |
| x^4 y^0 | 1.37514E-03 | 1.43214E-03 | -2.29481E-05 | 8.02671E-05 | -7.08460E-05 |
| x^2 y^2 | 2.24698E-04 | 1.92804E-04 | -1.54430E-04 | -1.02753E-05 | -2.29566E-05 |
| x^0 y^4 | -1.29326E-04 | -2.83018E-04 | -7.25766E-06 | 1.19793E-05 | -7.12111E-06 |
| x^4 y^1 | -1.43304E-04 | -8.14209E-05 | -9.70680E-06 | -2.93798E-06 | 3.43618E-06 |
| x^2 y^3 | -3.37239E-05 | 3.24514E-07 | 6.45706E-06 | -2.01459E-06 | 2.76982E-06 |
| x^0 y^5 | 1.74109E-05 | 4.75077E-05 | -3.46183E-06 | 5.65196E-08 | 7.40762E-07 |
| x^6 y^0 | -1.16028E-05 | 1.57429E-05 | -8.46018E-07 | -4.79025E-07 | 1.01475E-06 |
| x^4 y^2 | 1.10855E-06 | -1.89768E-06 | -5.86228E-07 | 9.29455E-08 | -8.17737E-08 |
| x^2 y^4 | 6.91621E-06 | 1.13882E-05 | -1.58046E-07 | 2.95336E-08 | 1.56655E-07 |
| x^0 y^6 | 4.00487E-06 | 8.58738E-06 | -5.03212E-07 | 2.58381E-07 | 6.16791E-09 |
| x^6 y^1 | -4.56638E-07 | -5.37659E-06 | 7.24202E-08 | -2.70062E-08 | 1.32694E-08 |
| x^4 y^3 | 3.85806E-07 | -2.62833E-06 | 7.23348E-08 | 3.00835E-08 | -1.15413E-07 |
| x^2 y^5 | -2.97916E-07 | -1.25760E-06 | -9.93621E-09 | 3.10091E-08 | -4.52776E-08 |
| x^0 y^7 | -1.21878E-07 | -4.54383E-07 | 1.00627E-08 | -9.06014E-09 | -9.31799E-09 |
| x^8 y^0 | -2.75664E-07 | -1.06467E-06 | 4.29560E-09 | 4.28135E-10 | -1.44084E-09 |
| x^6 y^2 | 2.25008E-07 | 5.94529E-07 | 1.51442E-09 | -1.78074E-08 | 2.31693E-08 |
| x^4 y^4 | -2.01362E-08 | 8.40335E-08 | 3.56272E-09 | 1.92810E-09 | 1.09225E-09 |
| x^2 y^6 | -5.90430E-08 | -2.97768E-07 | 4.03754E-09 | 2.28979E-09 | -1.13335E-09 |
| x^0 y^8 | -1.47995E-09 | -4.77896E-09 | 2.72814E-10 | -2.48776E-09 | 5.58966E-10 |
| x^8 y^1 |  |  | -1.95707E-09 | -1.70257E-09 | -1.46366E-09 |
| x^6 y^3 |  |  | -6.44138E-11 | -1.19312E-10 | 1.23046E-09 |
| x^4 y^5 |  |  | -1.36849E-11 | 4.47695E-10 | 6.19476E-10 |
| x^2 y^7 |  |  | 1.24875E-10 | -2.30615E-11 | 3.21687E-10 |
| x^0 y^9 |  |  | -6.91918E-11 | -8.94855E-12 | 4.96633E-11 |
| x^10 y^0 |  |  | 1.70282E-10 | 7.42339E-11 | -1.23571E-10 |
| x^8 y^2 |  |  | 2.24934E-12 | 2.37601E-10 | -3.04716E-10 |
| x^6 y^4 |  |  | 3.37067E-12 | -7.07739E-12 | -1.54154E-10 |
| x^4 y^6 |  |  | -2.27418E-11 | 5.91122E-12 | 1.03088E-11 |
| x^2 y^8 |  |  | 2.82575E-13 | -1.18488E-11 | -9.79045E-12 |
| x^0 y^10 |  |  | -5.02534E-12 | -8.25320E-13 | -4.54704E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 6 | 0 | 0 | 5 | 0 | 0 | decenter first |
| 9 | 0 | 0 | -5 | 0 | 0 | tilts first |
| 18 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 20 | 0 | 0 | -25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| up | width of the picture on the half mirror, twice the x of the chief ray at surface 19 | field (12.7, 21.9) | 8.1015 | mm | 0.05 | printed | inequality (48), Lup |
| und | width of the picture on the half mirror, twice the x of the chief ray at surface 19 | field (12.7, -21.9) | 7.01762 | mm | 0.05 | printed | inequality (48), Lund |

## Printed but not compared

- Focal length of the first group: 20.6758.
- The chief rays meet at the eye within a diameter of 4 mm, "even in the worst case". Here it is
  less than 2 mm.
- Fans of the blur on the retina in FIG. 5 to 7, scale 0.02 mm, and the grid of the picture in FIG.
  8. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Behind an ideal lens of 17 mm in place of the eye, every field is sharp to about 0.005 mm,
  and the picture is an upright rectangle of 4.6 x 8.0 mm, as in FIG. 5 to 8.
- The last coefficient of the toroid is printed as T10 = 5.66466E-07, on the page too. With this
  sign, light more than 10 deg to the side is totally reflected inside the lens, and the picture
  falls apart from 8 deg on. With a minus everything becomes sharp and the printed widths on the
  half mirror come out. So it is -5.66466E-07 here.
- The patent prints 45 mm from the half mirror to the retina. The design uses an ideal lens with a
  focal length of 17 mm for the eye, so the eye is 45 - 17 = 28 mm from the half mirror. The table
  here ends at the eye.
- The table of the patent has no tilts. The text gives them: the filter by -5 deg and the half
  mirror by 25 deg. FIG. 2 shows the directions. The coordinate break after the half mirror turns
  the axis along the reflected light.
- The glass of the filter has no printed Abbe number. The others are worked out in the patent under
  inequalities (45) and (46). The diffuser is taken to be of the same material as the last lens,
  which has the same index. The diffuser is a field of tiny lenses that spreads the light, and is a
  smooth surface here.
- The size of the beam is not printed. In FIG. 2 it is about 1 mm wide.
- The patent prints radii as 12.66031 and 14.97916 in table 1, and with more digits in table 4 under
  the name curvature. Table 4 is used.
- Coefficients that are printed as zero are left out.
