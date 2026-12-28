# Water immersion microscope objective 40x/1.0 for light sheet microscopy, with two pairs of freeform plates

- lens: US10302926B2/example-2
- source: US10302926B2
- example: second embodiment, tables 5 to 8
- type: microscope objective
- elements: 21
- surfaces: sphere, freeform XY polynomial, tilted and decentered
- materials: index at seven wavelengths
- configurations: 27
- object: near
- numerical_aperture: 1.0
- wavelength_um: 0.365 to 0.85
- reading: AI

## Description

A detection objective for light sheet microscopy, by Carl Zeiss Microscopy, from the patent
"Arrangement for light sheet microscopy". It looks through a tilted cover glass. Two pairs of
freeform plates take out the errors of the cover glass and set the depth of the focus. So the tilt
can be 25 to 27 deg, the cover glass 0.16 to 0.18 mm thick, and the object 0.35 to 0.45 mm away, and
no lens moves along the axis. The light leaves the objective nearly parallel, and a tube lens and a
glass block, both in the table, make the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- The object is in water, the material of surface 2.

## System

- Object at a distance of 0.35 from surface 1.
- Stop: surface 35, diameter 14.8.
- Numerical aperture at the object 1.0.
- Fields, object height in mm, as (x, y): (0, 0), (0, 0.1), (0, -0.1), (0.1, 0).
- Wavelengths: 0.365, 0.404, 0.43583, 0.47999, 0.54607, 0.64385, 0.85 um. The main one is 0.54607
  um.
- Image: surface 63, plane.

| position | object distance | a5 | d3 | y15 | y22 | y29 | y36 |
|---|---|---|---|---|---|---|---|
| 1 | 0.35 | 25 | 0.16 | -1.60811 | 1.60811 | -0.98223 | 0.98223 |
| 2 | 0.40 | 25 | 0.16 | -1.60811 | 1.60811 | 0.20103 | -0.20103 |
| 3 | 0.45 | 25 | 0.16 | -1.60811 | 1.60811 | 1.38924 | -1.38924 |
| 4 | 0.35 | 26 | 0.16 | -1.70905 | 1.70905 | -1.11069 | 1.11069 |
| 5 | 0.40 | 26 | 0.16 | -1.70905 | 1.70905 | 0.07332 | -0.07332 |
| 6 | 0.45 | 26 | 0.16 | -1.70905 | 1.70905 | 1.25987 | -1.25987 |
| 7 | 0.35 | 27 | 0.16 | -1.81311 | 1.81311 | -1.24433 | 1.24433 |
| 8 | 0.40 | 27 | 0.16 | -1.81311 | 1.81311 | -0.05925 | 0.05925 |
| 9 | 0.45 | 27 | 0.16 | -1.81311 | 1.81311 | 1.12584 | -1.12584 |
| 10 | 0.35 | 25 | 0.17 | -1.69493 | 1.69493 | -0.91535 | 0.91535 |
| 11 | 0.40 | 25 | 0.17 | -1.69493 | 1.69493 | 0.26749 | -0.26749 |
| 12 | 0.45 | 25 | 0.17 | -1.69493 | 1.69493 | 1.45657 | -1.45657 |
| 13 | 0.35 | 26 | 0.17 | -1.79992 | 1.79992 | -1.05037 | 1.05037 |
| 14 | 0.40 | 26 | 0.17 | -1.79992 | 1.79992 | 0.13313 | -0.13313 |
| 15 | 0.45 | 26 | 0.17 | -1.79992 | 1.79992 | 1.32033 | -1.32033 |
| 16 | 0.35 | 27 | 0.17 | -1.90799 | 1.90799 | -1.19053 | 1.19053 |
| 17 | 0.40 | 27 | 0.17 | -1.90799 | 1.90799 | -0.00603 | 0.00603 |
| 18 | 0.45 | 27 | 0.17 | -1.90799 | 1.90799 | 1.17952 | -1.17952 |
| 19 | 0.35 | 25 | 0.18 | -1.77977 | 1.77977 | -0.84579 | 0.84579 |
| 20 | 0.40 | 25 | 0.18 | -1.77977 | 1.77977 | 0.33669 | -0.33669 |
| 21 | 0.45 | 25 | 0.18 | -1.77977 | 1.77977 | 1.52676 | -1.52676 |
| 22 | 0.35 | 26 | 0.18 | -1.88849 | 1.88849 | -0.98694 | 0.98694 |
| 23 | 0.40 | 26 | 0.18 | -1.88849 | 1.88849 | 0.19609 | -0.19609 |
| 24 | 0.45 | 26 | 0.18 | -1.88849 | 1.88849 | 1.38405 | -1.38405 |
| 25 | 0.35 | 27 | 0.18 | -2.00000 | 2.00000 | -1.13291 | 1.13291 |
| 26 | 0.40 | 27 | 0.18 | -2.00000 | 2.00000 | 0.05103 | -0.05103 |
| 27 | 0.45 | 27 | 0.18 | -2.00000 | 2.00000 | 1.23713 | -1.23713 |

The thickness d, the angle a and the shifts y change with the position. a5 is the tilt of the cover glass in deg. The y move the four freeform plates. A minus sign before such a name turns the sign of the number around.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0.0000 | 1.3342 | water side of the cover glass, axes tilted, surface 1 in the patent |
| 3 | sphere | infinity | d3 | 1.5246 | surface 2 in the patent |
| 4 | sphere | infinity | 0.0000 | 1.3342 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 1.2000 | 1.3342 | surface 4 in the patent |
| 7 | sphere | -4.5119 | 2.9701 | 1.8083 | surface 5 in the patent |
| 8 | sphere | -5.1833 | 0.0500 | air | surface 6 in the patent |
| 9 | sphere | -9.3871 | 3.1929 | 1.4399 | surface 7 in the patent |
| 10 | sphere | -6.3663 | 0.0200 | air | surface 8 in the patent |
| 11 | sphere | -34.0326 | 2.6626 | 1.4399 | surface 9 in the patent |
| 12 | sphere | -10.6222 | 0.0200 | air | surface 10 in the patent |
| 13 | sphere | 28.0140 | 3.0266 | 1.4399 | surface 11 in the patent |
| 14 | sphere | -24.0690 | 0.2000 | air | surface 12 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 0.0000 | air | surface 13 in the patent |
| 17 | sphere | infinity | 1.4000 | 1.8083 | surface 14 in the patent |
| 18 | XY polynomial | infinity | 0.0000 | air | freeform face, surface 15 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0.0000 | air | surface 16 in the patent |
| 21 | sphere | infinity | 0.1000 | air | surface 17 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 0.0000 | air | surface 18 in the patent |
| 24 | XY polynomial | infinity | 1.4000 | 1.8083 | freeform face, surface 19 in the patent |
| 25 | sphere | infinity | 0.0000 | air | surface 20 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | 0.0000 | air | surface 21 in the patent |
| 28 | sphere | infinity | 0.1000 | air | surface 22 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | 0.0000 | air | surface 23 in the patent |
| 31 | sphere | infinity | 1.4000 | 1.8083 | surface 24 in the patent |
| 32 | XY polynomial | infinity | 0.0000 | air | freeform face, surface 25 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity | 0.0000 | air | surface 26 in the patent |
| 35 | sphere | infinity | 0.1000 | air | stop, surface 27 in the patent |
| 36 | coordinate break |  | 0 |  |  |
| 37 | sphere | infinity | 0.0000 | air | surface 28 in the patent |
| 38 | XY polynomial | infinity | 1.4000 | 1.8083 | freeform face, surface 29 in the patent |
| 39 | sphere | infinity | 0.0000 | air | surface 30 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | infinity | 0.0000 | air | surface 31 in the patent |
| 42 | sphere | infinity | 0.0200 | air | surface 32 in the patent |
| 43 | sphere | 47.8946 | 1.5000 | 1.6413 | surface 33 in the patent |
| 44 | sphere | 11.4953 | 5.3391 | 1.4399 | surface 34 in the patent |
| 45 | sphere | -15.7077 | 0.0200 | air | surface 35 in the patent |
| 46 | sphere | 15.2591 | 4.3880 | 1.4399 | surface 36 in the patent |
| 47 | sphere | -15.5375 | 1.4894 | 1.6413 | surface 37 in the patent |
| 48 | sphere | 7.7658 | 6.4441 | 1.4399 | surface 38 in the patent |
| 49 | sphere | -32.7088 | 0.0200 | air | surface 39 in the patent |
| 50 | sphere | 9.2942 | 4.0670 | 1.7434 | surface 40 in the patent |
| 51 | sphere | -22.7060 | 2.7663 | 1.5608 | surface 41 in the patent |
| 52 | sphere | 3.6115 | 3.1566 | air | surface 42 in the patent |
| 53 | sphere | -4.0162 | 0.8000 | 1.6166 | surface 43 in the patent |
| 54 | sphere | -14.3255 | 1.2490 | air | surface 44 in the patent |
| 55 | sphere | -6.8388 | 1.0000 | 1.7254 | surface 45 in the patent |
| 56 | sphere | 177.9012 | 2.9672 | 1.7162 | surface 46 in the patent |
| 57 | sphere | -6.2616 | 0.1503 | air | surface 47 in the patent |
| 58 | sphere | infinity | 126.5000 | air | surface 48 in the patent |
| 59 | sphere | 189.4170 | 10.9000 | 1.5821 | surface 49 in the patent |
| 60 | sphere | -189.4170 | 60.0000 | air | surface 50 in the patent |
| 61 | sphere | infinity | 80.0000 | 1.5187 | surface 51 in the patent |
| 62 | sphere | infinity | 48.2000 | air | surface 52 in the patent |
| 63 | sphere | infinity | 0.0000 |  | image |

The material column gives the index at 0.54607 um.

| material | name in the patent | 0.365 um | 0.404 um | 0.43583 um | 0.47999 um | 0.54607 um | 0.64385 um | 0.85 um |
|---|---|---|---|---|---|---|---|---|
| 1.3342 | water | 1.3466 | 1.3425 | 1.3399 | 1.3372 | 1.3342 | 1.3312 | 1.3269 |
| 1.5246 | K5 | 1.5441 | 1.5374 | 1.5334 | 1.5291 | 1.5246 | 1.5202 | 1.5151 |
| 1.8083 | NLASF44 | 1.8481 | 1.8342 | 1.8259 | 1.8173 | 1.8083 | 1.7998 | 1.7901 |
| 1.4399 | SFPL53 | 1.4499 | 1.4465 | 1.4444 | 1.4422 | 1.4399 | 1.4376 | 1.4348 |
| 1.6413 | NKZFS11 | 1.6764 | 1.6640 | 1.6567 | 1.6492 | 1.6413 | 1.6340 | 1.6255 |
| 1.7434 | SNBH53 | 1.8013 | 1.7798 | 1.7677 | 1.7556 | 1.7434 | 1.7324 | 1.7203 |
| 1.5608 | NKZFS2 | 1.5838 | 1.5759 | 1.5711 | 1.5661 | 1.5608 | 1.5557 | 1.5495 |
| 1.6166 | NKZFS4 | 1.6487 | 1.6374 | 1.6307 | 1.6238 | 1.6166 | 1.6099 | 1.6021 |
| 1.7254 | NKZFS8 | 1.7769 | 1.7580 | 1.7472 | 1.7364 | 1.7254 | 1.7153 | 1.7042 |
| 1.7162 | NLAK8 | 1.7457 | 1.7354 | 1.7294 | 1.7230 | 1.7162 | 1.7096 | 1.7019 |
| 1.5821 | NBALF4 | 1.6066 | 1.5981 | 1.5930 | 1.5877 | 1.5821 | 1.5768 | 1.5707 |
| 1.5187 | NBK7 | 1.5363 | 1.5303 | 1.5267 | 1.5228 | 1.5187 | 1.5147 | 1.5098 |

Refractive index at each wavelength, from the patent.

| term | surface 18 | surface 24 | surface 32 | surface 38 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 6.7323E-04 | 6.7323E-04 |  |  |
| x^0 y^2 | 4.1985E-04 | 4.1985E-04 |  |  |
| x^2 y^1 | 3.1255E-04 | 3.1255E-04 | -2.3237E-04 | -2.3237E-04 |
| x^0 y^3 | 9.7271E-05 | 9.7271E-05 | -7.7885E-05 | -7.7885E-05 |
| x^4 y^0 | 3.3902E-05 | 3.3902E-05 |  |  |
| x^2 y^2 | 1.8174E-06 | 1.8174E-06 |  |  |
| x^0 y^4 | 1.1640E-06 | 1.1640E-06 |  |  |
| x^4 y^1 | -9.0013E-07 | -9.0013E-07 | 4.9977E-07 | 4.9977E-07 |
| x^2 y^3 | -7.1391E-07 | -7.1391E-07 | 3.2674E-07 | 3.2674E-07 |
| x^0 y^5 | -2.5311E-07 | -2.5311E-07 | 9.9591E-08 | 9.9591E-08 |
| x^6 y^0 | 2.1008E-07 | 2.1008E-07 |  |  |
| x^4 y^2 | 1.0556E-08 | 1.0556E-08 |  |  |
| x^2 y^4 | 1.3341E-08 | 1.3341E-08 |  |  |
| x^0 y^6 | 5.3998E-09 | 5.3998E-09 |  |  |
| x^6 y^1 |  |  | -1.3006E-09 | -1.3006E-09 |
| x^4 y^3 |  |  | -1.1181E-09 | -1.1181E-09 |
| x^2 y^5 |  |  | -6.7032E-10 | -6.7032E-10 |
| x^0 y^7 |  |  | -1.6929E-10 | -1.6929E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -a5 | 0 | 0 | decenter first |
| 5 | 0 | -0.079265 | a5 | 0 | 0 | decenter first |
| 15 | 0 | y15 | 0 | 0 | 0 | decenter first |
| 19 | 0 | -y15 | 0 | 0 | 0 | decenter first |
| 22 | 0 | y22 | 0 | 0 | 0 | decenter first |
| 26 | 0 | -y22 | 0 | 0 | 0 | decenter first |
| 29 | 0 | y29 | 0 | 0 | 0 | decenter first |
| 33 | 0 | -y29 | 0 | 0 | 0 | decenter first |
| 36 | 0 | y36 | 0 | 0 | 0 | decenter first |
| 40 | 0 | -y36 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m1 | magnification, size of the picture divided by size of the object | position 1, fields (0, 0) and (0, 0.05) | -40 |  | 2 | printed | paragraph 40, "40:1", with a tube lens that is not shown |

## Printed but not compared

- Drawings with rays. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The positions are sharp to about 0.045 mm RMS in the picture, which is about 0.001 mm in
  the object.
- The patent gives the turns of the axes in the way of the program CODE V, where a positive ADE
  turns the z axis towards +y. So the signs of the turns about x are reversed here. The shifts keep
  their sign.
- The numerical aperture is index times sine, in water. The printed diameter of the stop gives the
  same within 0.012.
- The shift of the axes behind the cover glass is printed only for position 1. In the other
  positions the picture is a little off the axis with this number, but as sharp.
- The magnification with the tube lens of the table is -41.5. The patent says 40:1 with a tube lens
  that is not shown.
- Table 7 holds both sets of coefficients. The second set starts where X2Y comes again.
