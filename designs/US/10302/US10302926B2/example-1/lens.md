# Water immersion microscope objective 39x/1.0 for light sheet microscopy, with two freeform plates

- lens: US10302926B2/example-1
- source: US10302926B2
- example: first embodiment, tables 1 to 4
- type: microscope objective
- elements: 20
- surfaces: sphere, freeform XY polynomial, tilted and decentered
- materials: index at five wavelengths
- configurations: 9
- object: near
- numerical_aperture: 1.0
- wavelength_um: 0.435 to 0.656
- reading: AI

## Description

A detection objective for light sheet microscopy, by Carl Zeiss Microscopy, from the patent
"Arrangement for light sheet microscopy". It looks through a cover glass that is tilted by 32 deg,
which would spoil the picture. Two plates close to the stop, each with one freeform face, take out
that error. They are shifted against each other for each thickness of the cover glass. The space
behind the front lens changes with the depth of the focus. The light leaves the objective nearly
parallel, and a tube lens and a glass block, both in the table, make the picture.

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

- Object at a distance of 0.20 from surface 1.
- Stop: surface 23, diameter 16.54.
- Numerical aperture at the object 1.0.
- Fields, object height in mm, as (x, y): (0, 0), (0, 0.2), (0, -0.2), (0.2, 0).
- Wavelengths: 0.435, 0.486, 0.546, 0.587, 0.656 um. The main one is 0.546 um.
- Image: surface 51, plane.

| position | object distance | d3 | d8 | y17 | y24 | y5 |
|---|---|---|---|---|---|---|
| 1 | 0.20 | 0.15 | 0.0552 | 0.1394 | -0.1394 | -0.07463 |
| 2 | 0.20 | 0.17 | 0.0552 | 0.1582 | -0.1582 | -0.04861 |
| 3 | 0.20 | 0.19 | 0.0552 | 0.1770 | -0.1770 | -0.02261 |
| 4 | 0.25 | 0.15 | 0.0200 | 0.1394 | -0.1394 | -0.03014 |
| 5 | 0.25 | 0.17 | 0.0200 | 0.1582 | -0.1582 | -0.00416 |
| 6 | 0.25 | 0.19 | 0.0200 | 0.1770 | -0.1770 | 0.02180 |
| 7 | 0.15 | 0.15 | 0.1145 | 0.1394 | -0.1394 | -0.08492 |
| 8 | 0.15 | 0.17 | 0.1145 | 0.1582 | -0.1582 | -0.05890 |
| 9 | 0.15 | 0.19 | 0.1145 | 0.1770 | -0.1770 | -0.03288 |

The spaces d and the shifts y change with the position. y5 is the shift at surface 5, y17 and y24 move the two freeform plates. "-y17" is the same number with the other sign.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0.0000 | 1.3342 | water side of the cover glass, axes tilted, surface 1 in the patent |
| 3 | sphere | infinity | d3 | 1.5246 | surface 2 in the patent |
| 4 | sphere | infinity | 0.0000 | 1.3342 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 1.8695 | 1.3342 | surface 4 in the patent |
| 7 | sphere | -2.6003 | 2.1353 | 1.8858 | surface 5 in the patent |
| 8 | sphere | -4.6951 | d8 | air | surface 6 in the patent |
| 9 | sphere | -10.1283 | 2.9429 | 1.4985 | surface 7 in the patent |
| 10 | sphere | -5.8423 | 0.0200 | air | surface 8 in the patent |
| 11 | sphere | -168.9298 | 3.3850 | 1.4399 | surface 9 in the patent |
| 12 | sphere | -10.9746 | 0.0200 | air | surface 10 in the patent |
| 13 | sphere | -991.4694 | 1.0000 | 1.4601 | surface 11 in the patent |
| 14 | sphere | 13.9348 | 5.8585 | 1.4399 | surface 12 in the patent |
| 15 | sphere | -16.4609 | 0.1000 | air | surface 13 in the patent |
| 16 | sphere | infinity | 0.1000 | air | surface 14 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 0.0000 | air | surface 15 in the patent |
| 19 | sphere | infinity | 1.5000 | 2.0117 | surface 16 in the patent |
| 20 | XY polynomial | infinity | 0.0000 | air | freeform face, surface 17 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | 0.0000 | air | surface 18 in the patent |
| 23 | sphere | infinity | 0.2000 | air | stop, surface 19 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | 0.0000 | air | surface 20 in the patent |
| 26 | XY polynomial | infinity | 1.5000 | 2.0117 | freeform face, surface 21 in the patent |
| 27 | sphere | infinity | 0.0000 | air | surface 22 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0.0000 | air | surface 23 in the patent |
| 30 | sphere | infinity | 0.1000 | air | surface 24 in the patent |
| 31 | sphere | 45.4816 | 1.5000 | 1.6413 | surface 25 in the patent |
| 32 | sphere | 11.4710 | 5.7460 | 1.4399 | surface 26 in the patent |
| 33 | sphere | -35.4596 | 0.0200 | air | surface 27 in the patent |
| 34 | sphere | 11.3109 | 5.7621 | 1.4399 | surface 28 in the patent |
| 35 | sphere | -45.2192 | 1.4000 | 1.6413 | surface 29 in the patent |
| 36 | sphere | 8.6183 | 4.6293 | 1.4399 | surface 30 in the patent |
| 37 | sphere | -148.3167 | 0.0200 | air | surface 31 in the patent |
| 38 | sphere | 7.4611 | 3.6257 | 1.7434 | surface 32 in the patent |
| 39 | sphere | 43.8435 | 1.1000 | 1.5510 | surface 33 in the patent |
| 40 | sphere | 3.8005 | 5.9878 | air | surface 34 in the patent |
| 41 | sphere | -4.7035 | 0.8000 | 1.6166 | surface 35 in the patent |
| 42 | sphere | -15.8946 | 1.2733 | air | surface 36 in the patent |
| 43 | sphere | -7.4287 | 1.0000 | 1.6166 | surface 37 in the patent |
| 44 | sphere | 10.6637 | 4.8693 | 1.6099 | surface 38 in the patent |
| 45 | sphere | -7.6635 | 0.0200 | air | surface 39 in the patent |
| 46 | sphere | infinity | 126.5000 | air | surface 40 in the patent |
| 47 | sphere | 189.4170 | 10.9000 | 1.5821 | surface 41 in the patent |
| 48 | sphere | -189.4170 | 60.0000 | air | surface 42 in the patent |
| 49 | sphere | infinity | 80.0000 | 1.5187 | surface 43 in the patent |
| 50 | sphere | infinity | 48.2000 | air | surface 44 in the patent |
| 51 | sphere | infinity | 0.0000 |  | image |

The material column gives the index at 0.546 um.

| material | name in the patent | 0.435 um | 0.486 um | 0.546 um | 0.587 um | 0.656 um |
|---|---|---|---|---|---|---|
| 1.3342 | water | 1.3400 | 1.3369 | 1.3342 | 1.3328 | 1.3309 |
| 1.5246 | K5 | 1.5335 | 1.5286 | 1.5246 | 1.5225 | 1.5198 |
| 1.8858 | NLASF31 | 1.9082 | 1.8957 | 1.8858 | 1.8807 | 1.8743 |
| 1.4985 | SFPL51 | 1.5046 | 1.5012 | 1.4985 | 1.4970 | 1.4951 |
| 1.4399 | SFPL53 | 1.4445 | 1.4420 | 1.4399 | 1.4388 | 1.4373 |
| 1.4601 | SIO2 | 1.4667 | 1.4631 | 1.4601 | 1.4585 | 1.4564 |
| 2.0117 | SLAH79 | 2.0501 | 2.0285 | 2.0117 | 2.0034 | 1.9930 |
| 1.6413 | NKZFS11 | 1.6569 | 1.6483 | 1.6413 | 1.6378 | 1.6332 |
| 1.7434 | SNBH53 | 1.7680 | 1.7542 | 1.7434 | 1.7381 | 1.7313 |
| 1.5510 | STIL1 | 1.5635 | 1.5566 | 1.5510 | 1.5481 | 1.5446 |
| 1.6166 | NKZFS4 | 1.6309 | 1.6230 | 1.6166 | 1.6134 | 1.6092 |
| 1.6099 | NSK2 | 1.6208 | 1.6149 | 1.6099 | 1.6074 | 1.6041 |
| 1.5821 | NBALF4 | 1.5931 | 1.5871 | 1.5821 | 1.5796 | 1.5763 |
| 1.5187 | NBK7 | 1.5268 | 1.5224 | 1.5187 | 1.5168 | 1.5143 |

Refractive index at each wavelength, from the patent.

| term | surface 20 | surface 26 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -3.2154E-03 | -3.2154E-03 |
| x^0 y^2 | -7.3916E-04 | -7.3916E-04 |
| x^2 y^1 | -1.0149E-04 | -1.0149E-04 |
| x^0 y^3 | 5.6987E-05 | 5.6987E-05 |
| x^4 y^0 | -1.9215E-05 | -1.9215E-05 |
| x^2 y^2 | -2.2498E-05 | -2.2498E-05 |
| x^0 y^4 | -1.4522E-05 | -1.4522E-05 |
| x^4 y^1 | 2.1058E-06 | 2.1058E-06 |
| x^2 y^3 | 2.4235E-06 | 2.4235E-06 |
| x^0 y^5 | 1.1379E-06 | 1.1379E-06 |
| x^6 y^0 | 1.8211E-07 | 1.8211E-07 |
| x^4 y^2 | -7.2456E-08 | -7.2456E-08 |
| x^2 y^4 | -9.9696E-08 | -9.9696E-08 |
| x^0 y^6 | -4.7971E-08 | -4.7971E-08 |
| x^6 y^1 | 9.8290E-09 | 9.8290E-09 |
| x^4 y^3 | 9.9328E-09 | 9.9328E-09 |
| x^2 y^5 | 8.1740E-09 | 8.1740E-09 |
| x^0 y^7 | 2.3963E-09 | 2.3963E-09 |
| x^8 y^0 | -5.2562E-10 | -5.2562E-10 |
| x^6 y^2 | -2.6458E-10 | -2.6458E-10 |
| x^4 y^4 | -5.7468E-10 | -5.7468E-10 |
| x^2 y^6 | -4.3483E-10 | -4.3483E-10 |
| x^0 y^8 | -7.1325E-11 | -7.1325E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -32 | 0 | 0 | decenter first |
| 5 | 0 | y5 | 32 | 0 | 0 | decenter first |
| 17 | 0 | y17 | 0 | 0 | 0 | decenter first |
| 21 | 0 | -y17 | 0 | 0 | 0 | decenter first |
| 24 | 0 | y24 | 0 | 0 | 0 | decenter first |
| 28 | 0 | -y24 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m1 | magnification, size of the picture divided by size of the object | position 1, fields (0, 0) and (0, 0.1) | -39 |  | 0.5 | printed | paragraph 17, "approximately 39 times" |

## Printed but not compared

- Drawings with rays. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. All nine positions are sharp to 0.07 mm RMS in the picture, which is less than 0.002 mm in
  the object.
- The patent gives the turns of the axes in the way of the program CODE V, where a positive ADE
  turns the z axis towards +y. So the signs of the turns about x are reversed here. The shifts keep
  their sign.
- The numerical aperture is index times sine, in water. The printed diameter of the stop gives the
  same within 0.012.
- In position 4 the patent prints -0.1394 for both plates. The plates always move against each
  other, so the first one is read as 0.1394.
- Table 3 prints Y2 as "-73916E-04", read as -7.3916E-04. It prints "X3" for the term that must be
  X4.
- Table 1 writes the glass SNBK53 where table 4 has SNBH53.
- The two faces 20 and 26 have the same freeform coefficients.
