# Water immersion microscope objective 40x/1.0 for light sheet microscopy, with a freeform front lens

- lens: US10048482B2/example-2
- source: US10048482B2
- example: second embodiment, tables 2 and 6 to 9
- type: microscope objective
- elements: 19
- surfaces: sphere, freeform XY polynomial, tilted and decentered
- materials: index at seven wavelengths
- configurations: 1
- object: near
- numerical_aperture: 1.0
- wavelength_um: 0.365 to 0.85
- reading: AI

## Description

A detection objective for light sheet microscopy, by Carl Zeiss Microscopy, from the patent
"Arrangement for light sheet microscopy". It looks through the bottom of a petri dish, 0.5 mm thick
and tilted by 26 deg. Both faces of the front lens are freeform and take out the error of the dish.
Two more freeform plates near the stop set the depth of the focus when they are shifted against each
other. The light leaves the objective nearly parallel, and a tube lens and a glass block, both in
the table, make the picture.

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

- Object at a distance of 0.245 from surface 1.
- Stop: surface 23, diameter 14.
- Numerical aperture at the object 1.0.
- Fields, object height in mm, as (x, y): (0, 0), (0, 0.1), (0, -0.1), (0.1, 0).
- Wavelengths: 0.365, 0.404, 0.43583, 0.47999, 0.54607, 0.64385, 0.85 um. The main one is 0.54607
  um.
- Image: surface 49, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | sphere | infinity | 0.0000 | 1.3341 | water side of the cover glass, axes tilted, surface 1 in the patent |
| 3 | sphere | infinity | 0.5000 | 1.5245 | surface 2 in the patent |
| 4 | sphere | infinity | 0.000 | 1.3341 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | 1.3151 | 1.3341 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | -50.5238 | 0 | 1.8881 | freeform face, surface 5 in the patent |
| 9 | coordinate break |  | 3.2294 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -5.7892 | 0 | air | freeform face, surface 6 in the patent |
| 12 | coordinate break |  | 0.0500 |  |  |
| 13 | sphere | -11.0100 | 2.9446 | 1.4398 | surface 7 in the patent |
| 14 | sphere | -6.0013 | 0.0200 | air | surface 8 in the patent |
| 15 | sphere | -28.8901 | 2.6092 | 1.4398 | surface 9 in the patent |
| 16 | sphere | -10.4976 | 0.0200 | air | surface 10 in the patent |
| 17 | sphere | 762.0778 | 2.3473 | 1.4398 | surface 11 in the patent |
| 18 | sphere | -18.5588 | 0.2000 | air | surface 12 in the patent |
| 19 | sphere | infinity | 0.0000 | air | surface 13 in the patent |
| 20 | sphere | infinity | 2.0000 | 1.8083 | surface 14 in the patent |
| 21 | XY polynomial | infinity | 0.0000 | air | freeform face, surface 15 in the patent |
| 22 | sphere | infinity | 0.0000 | air | surface 16 in the patent |
| 23 | sphere | infinity | 0.1000 | air | stop, surface 17 in the patent |
| 24 | sphere | infinity | 0.0000 | air | surface 18 in the patent |
| 25 | XY polynomial | infinity | 2.0000 | 1.8083 | freeform face, surface 19 in the patent |
| 26 | sphere | infinity | 0.0000 | air | surface 20 in the patent |
| 27 | sphere | infinity | 0.0000 | air | surface 21 in the patent |
| 28 | sphere | infinity | 0.2000 | air | surface 22 in the patent |
| 29 | sphere | 326.2293 | 1.5000 | 1.6413 | surface 23 in the patent |
| 30 | sphere | 14.9519 | 5.3676 | 1.4398 | surface 24 in the patent |
| 31 | sphere | -12.5201 | 0.2000 | air | surface 25 in the patent |
| 32 | sphere | 15.2010 | 4.6527 | 1.4398 | surface 26 in the patent |
| 33 | sphere | -12.2645 | 1.4000 | 1.6413 | surface 27 in the patent |
| 34 | sphere | 7.6708 | 4.2387 | 1.4398 | surface 28 in the patent |
| 35 | sphere | -31.6920 | 0.3584 | air | surface 29 in the patent |
| 36 | sphere | 9.5134 | 5.5986 | 1.7434 | surface 30 in the patent |
| 37 | sphere | -17.3976 | 1.8434 | 1.5608 | surface 31 in the patent |
| 38 | sphere | 3.8076 | 3.0034 | air | surface 32 in the patent |
| 39 | sphere | -4.0995 | 0.8000 | 1.6166 | surface 33 in the patent |
| 40 | sphere | -49.2892 | 1.4283 | air | surface 34 in the patent |
| 41 | sphere | -7.5925 | 1.0000 | 1.7253 | surface 35 in the patent |
| 42 | sphere | -114.7567 | 2.8535 | 1.7161 | surface 36 in the patent |
| 43 | sphere | -6.0984 | 0.0200 | air | surface 37 in the patent |
| 44 | sphere | infinity | 126.5000 | air | surface 38 in the patent |
| 45 | sphere | 189.4170 | 10.9000 | 1.5821 | surface 39 in the patent |
| 46 | sphere | -189.4170 | 60.0000 | air | surface 40 in the patent |
| 47 | sphere | infinity | 80.0000 | air | surface 41 in the patent |
| 48 | sphere | infinity | 48.2000 | 1.5187 | surface 42 in the patent |
| 49 | sphere | infinity | 0.0000 |  | image |

The material column gives the index at 0.54607 um.

| material | name in the patent | 0.365 um | 0.404 um | 0.43583 um | 0.47999 um | 0.54607 um | 0.64385 um | 0.85 um |
|---|---|---|---|---|---|---|---|---|
| 1.3341 | water at 23 °C | 1.3467 | 1.3425 | 1.3399 | 1.3371 | 1.3341 | 1.3311 | 1.3268 |
| 1.5245 | K5 | 1.5441 | 1.5374 | 1.5333 | 1.5290 | 1.5245 | 1.5202 | 1.5151 |
| 1.8881 | SLAH58 | 1.9391 | 1.9211 | 1.9104 | 1.8994 | 1.8881 | 1.8775 | 1.8658 |
| 1.4398 | SFPL53 | 1.4498 | 1.4464 | 1.4444 | 1.4422 | 1.4398 | 1.4375 | 1.4348 |
| 1.8083 | NLASF44 | 1.8481 | 1.8342 | 1.8259 | 1.8173 | 1.8083 | 1.7998 | 1.7901 |
| 1.6413 | NKZFS11 | 1.6763 | 1.6640 | 1.6567 | 1.6491 | 1.6413 | 1.6339 | 1.6254 |
| 1.7434 | SNBH53 | 1.8012 | 1.7798 | 1.7676 | 1.7555 | 1.7434 | 1.7323 | 1.7202 |
| 1.5608 | NKZFS2 | 1.5838 | 1.5759 | 1.5711 | 1.5661 | 1.5608 | 1.5557 | 1.5494 |
| 1.6166 | NKZFS4 | 1.6486 | 1.6373 | 1.6307 | 1.6238 | 1.6166 | 1.6098 | 1.6020 |
| 1.7253 | NKZFS8 | 1.7769 | 1.7580 | 1.7472 | 1.7363 | 1.7253 | 1.7153 | 1.7042 |
| 1.7161 | NKLAK8 | 1.7457 | 1.7355 | 1.7294 | 1.7229 | 1.7161 | 1.7096 | 1.7018 |
| 1.5821 | NBALF4 | 1.6065 | 1.5981 | 1.5930 | 1.5876 | 1.5821 | 1.5768 | 1.5706 |
| 1.5187 | NBK7 | 1.5362 | 1.5303 | 1.5266 | 1.5228 | 1.5187 | 1.5147 | 1.5098 |

Refractive index at each wavelength, from the patent.

| term | surface 8 | surface 11 | surface 21 | surface 25 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^1 | -7.4104E-02 | -1.2654E-01 |  |  |
| x^2 y^0 | -6.1791E-02 | 3.4516E-03 |  |  |
| x^0 y^2 | -6.7701E-02 | 5.4734E-04 |  |  |
| x^2 y^1 | 4.9894E-03 | -1.0811E-03 | -9.8736E-04 | -9.8736E-04 |
| x^0 y^3 | 7.7251E-03 | -8.8831E-04 | -3.3167E-04 | -3.3167E-04 |
| x^4 y^0 | -3.5997E-03 | 4.2200E-05 |  |  |
| x^2 y^2 | -7.9746E-03 | -3.7175E-05 |  |  |
| x^0 y^4 | -4.4505E-03 | -8.4836E-05 |  |  |
| x^4 y^1 | -1.8385E-04 | -1.7277E-05 | 7.5993E-07 | 7.5993E-07 |
| x^2 y^3 | -5.2709E-04 | -3.4851E-05 | 5.5087E-07 | 5.5087E-07 |
| x^0 y^5 | -8.3091E-04 | -2.3536E-05 | 1.7984E-07 | 1.7984E-07 |
| x^6 y^0 | -3.4909E-05 | -2.4403E-07 |  |  |
| x^4 y^2 | -4.4370E-04 | -4.4743E-06 |  |  |
| x^2 y^4 | -9.3741E-04 | -8.6894E-06 |  |  |
| x^0 y^6 | -5.3721E-04 | -5.3688E-06 |  |  |
| x^6 y^1 | 2.1565E-04 | 5.3090E-07 | 1.4421E-08 | 1.4421E-08 |
| x^4 y^3 | 8.7263E-04 | 2.3837E-06 | 1.3706E-08 | 1.3706E-08 |
| x^2 y^5 | 1.3599E-03 | 3.7312E-06 | 7.9007E-09 | 7.9007E-09 |
| x^0 y^7 | 7.6398E-04 | 1.9795E-06 | 1.6883E-09 | 1.6883E-09 |
| x^8 y^0 | -5.6173E-05 | -9.9068E-08 |  |  |
| x^6 y^2 | -2.6477E-04 | -6.8055E-07 |  |  |
| x^4 y^4 | -5.0864E-04 | -1.5656E-06 |  |  |
| x^2 y^6 | -5.14824E-04 | -1.4937E-06 |  |  |
| x^0 y^8 | -2.1138E-04 | -4.6521E-07 |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -26 | 0 | 0 | decenter first |
| 5 | 0 | -0.233 | 26 | 0 | 0 | decenter first |
| 7 | 0 | 0 | 4.397939 | 0 | 0 | decenter first |
| 9 | 0 | 0 | -4.397939 | 0 | 0 | tilts first |
| 10 | 0 | 0 | 7.681883 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -7.681883 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m1 | magnification, size of the picture divided by size of the object | fields (0, 0) and (0, 0.05) | -40 |  | 2.5 | printed | paragraph 33 |

## Printed but not compared

- Drawings with rays. See the PDF.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The picture is sharp to about 0.03 mm RMS, which is less than 0.001 mm in the object.
- The patent gives the turns of the axes in the way of the program CODE V, where a positive ADE
  turns the z axis towards +y. So the signs of the turns about x are reversed here. The shifts keep
  their sign.
- The numerical aperture is index times sine, in water. The printed diameter of the stop gives the
  same within 0.012.
- The tables have many misprints. Each one below was found because the picture is far from sharp
  with the printed number, and sharp with the corrected one.
- Surface 8: X2 is printed -6.1791E-01 and read as -6.1791E-02, Y2 is printed -6.7701E-01 and read
  as -6.7701E-02. X2Y6 is printed "-514824E-04" and read as -5.14824E-04. Y6 is printed three times.
  The second one is read as X6Y2 and the third as Y8.
- Surface 11: X2Y5 is printed 3.7312E-07 and read as 3.7312E-06.
- The object distance is printed "02000". The text says that the focus moves by 0.05 mm to both
  sides, over a range of 0.1 mm, and with the plates in the middle the picture is sharp at 0.245 mm.
  So 0.245 is used, a fitted number. The middle of 0.2 to 0.3 would be 0.25, but the picture is less
  sharp there (0.1 mm).
- With the plates (surfaces 21 and 25) shifted by -0.26 and 0.26 in y the focus is at 0.2, with 0.32
  and -0.32 at 0.3. The patent prints no shifts for this example.
- The first embodiment (tables 1 and 3 to 5) is not in the LensAtlas. Two of its numbers are copies
  from another table and the true ones are not printed.
- Table 6 has misprints in the names of glasses: NKZF511, NKZF54, NKZF58 and NLAK8 stand for
  NKZFS11, NKZFS4, NKZFS8 and NKLAK8 in table 2.
