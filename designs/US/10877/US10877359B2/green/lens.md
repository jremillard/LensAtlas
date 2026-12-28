# Laser scanning projector with a freeform lens, 410 mm, green path

- lens: US10877359B2/green
- source: US10877359B2
- example: fourth embodiment, green light source (tables 4, 6, 8 and 10)
- type: laser scanning lens
- elements: 9
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: about 0.27
- wavelength_um: 0.525
- reading: AI

## Description

The optics of a tiny projector by Sony that draws a picture with a laser beam, from the patent
"Projection optical system, image projection apparatus, and image projection system for a laser
scanning projector". A small asphere makes the light of a laser diode parallel. Two dichroic mirrors
join it with the red and the blue beam. Lens L2 makes a first focus just before the small scanning
mirror, and the lenses L3 and L4 send it on to the screen. L4 has two freeform surfaces that take
out the distortion of the picture. They have a term with x alone, so they are tilted at the center.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror
  turns it again. The material after a mirror is the one before it.
- Index and Abbe number are at the d line (587.6 nm).
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.
- XY polynomial: the sum of the coefficients times x^i y^j is added to the conic with the radius and
  K.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 0.906 from surface 1.
- Numerical aperture at the object 0.266.
- Stop: surface 9, diameter 1.
- Fields, object height in mm as (x, y): (0, 0).
- Wavelengths: 0.525 um. The main one is 0.525 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1.9231 | 2 | 1.509203 / 56.53 | collimator L1G |
| 2 | even asphere | -1.29056 | 7.238 | air |  |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | infinity | 0 | mirror | dichroic mirror M2 |
| 5 | coordinate break |  | -6 |  |  |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 0 | mirror | dichroic mirror M3 |
| 8 | coordinate break |  | 5 |  |  |
| 9 | sphere | 2.7 | 2.5 | 1.65844 / 50.88 | stop, lens L2 |
| 10 | sphere | -2.7 | 1 | 1.834 / 37.16 |  |
| 11 | sphere | 15.255 | 7.991 | air |  |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 0 | mirror | scanning mirror MM |
| 14 | coordinate break |  | -13.491 |  |  |
| 15 | sphere | 138.106 | -1.6 | 1.654115 / 39.68 | lens L3 |
| 16 | sphere | -9.385 | -6.76 | 1.496999 / 81.54 |  |
| 17 | sphere | 11.710 | -5.162 | air |  |
| 18 | XY polynomial | 14.64813991 | -3 | 1.509203 / 56.53 | lens L4 |
| 19 | XY polynomial | 8.96277205 | -410 | air |  |
| 20 | sphere | infinity |  |  | image, the projection plane |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.44774E-01 | 1.38887E+00 | -5.61328E+00 | 1.30538E+01 |
| 2 | 0 | 3.10125E-02 | 1.93914E-02 | 1.94539E-02 | -2.06866E-02 |

| term | surface 18 | surface 19 |
|---|---|---|
| K | 7.017049E-03 | -3.163105E-01 |
| x^1 y^0 | -1.377367E-02 | -1.316788E-02 |
| x^2 y^0 | -2.092779E-02 | -3.010723E-02 |
| x^0 y^2 | -3.355884E-02 | -4.183012E-02 |
| x^3 y^0 | 1.852425E-04 | 1.578990E-04 |
| x^1 y^2 | 2.423261E-03 | 2.178551E-03 |
| x^4 y^0 | 1.759327E-04 | 8.000437E-05 |
| x^2 y^2 | 1.186193E-04 | -3.206147E-05 |
| x^0 y^4 | -2.012919E-05 | -8.238114E-05 |
| x^5 y^0 | -5.097167E-06 | -3.830976E-06 |
| x^3 y^2 | 3.528564E-05 | 2.467413E-05 |
| x^1 y^4 | 4.533595E-05 | 3.682529E-05 |
| x^6 y^0 | -3.918957E-06 | -2.899689E-06 |
| x^4 y^2 | -1.127254E-05 | -8.730492E-06 |
| x^2 y^4 | -1.068674E-05 | -9.535164E-06 |
| x^0 y^6 | 2.100713E-07 | -3.545363E-08 |
| x^7 y^0 | 3.155964E-08 | 1.992421E-08 |
| x^5 y^2 | 3.332736E-07 | 3.474137E-07 |
| x^3 y^4 | 1.496163E-07 | 4.856612E-07 |
| x^1 y^6 | -3.378643E-07 | -2.068281E-07 |
| x^8 y^0 | 3.919494E-08 | 2.224543E-08 |
| x^6 y^2 | 6.467347E-08 | 2.454942E-08 |
| x^4 y^4 | 1.671423E-07 | 6.136823E-08 |
| x^2 y^6 | 9.063788E-09 | -7.511125E-09 |
| x^0 y^8 | 2.204509E-09 | -8.154143E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 5 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 6 | 0 | 0 | 0 | -45 | 0 | decenter first |
| 8 | 0 | 0 | 0 | -45 | 0 | decenter first |
| 12 | 0 | 0 | 0 | 44 | 0 | decenter first |
| 14 | 0 | 0 | 0 | 44 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the image surface to the sharpest point of the light, along the light | center, narrow beam | 0 | mm | 15 | plot | read from the plot of the beam width against the place of the screen, FIG. 8 and 9; the laser beam is narrowest at 0 and -2 mm |
| x | x of the spot | center, mirror not turned | 0 | mm | 0.5 | plot | read from the plot, FIG. 11: one of the spots is at 0 |
| y | y of the spot | center, mirror not turned | 0 | mm | 0.5 | plot | read from the plot, FIG. 11: one of the spots is at 0 |

## Printed but not compared

- Beam diameter on the screen: 0.072 mm horizontal and 0.082 mm vertical (1/e²). It comes from the
  diffraction of a laser beam, not from rays.
- Beam diameters with lens L2 moved by -0.3 to 0.3 mm, FIG. 12 and 13.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Narrow light comes to a point about 12 mm behind the projection plane with the printed
  indices, which are for 587.6 nm, and about 11 mm in front of it with indices for the green laser
  that follow from the Abbe numbers. The plane is 410 mm away. The narrow laser beam of the plots
  has its waist at the plane. When the scanning mirror is turned by 5 degrees to each side in both
  directions, the spots fill a field from about -12.9 to 11.6 mm and from -9.5 to 9.5 mm. The plot
  in FIG. 11 shows -12.8 to 11.4 mm and -9.2 to 9.2 mm.
- The patent prints one path for each laser. This file is the green one (tables 4, 6, 8 and 10). The
  red path has the collimator of table 7 and the wavelength 640 nm. Its light source is 0.971 mm in
  front of the collimator, and mirror M1 is 12 mm in front of M3. The blue path has the collimator
  of table 9, 0.993 mm behind the light source, and no turn before M3. All numbers are in text.md.
- The patent gives the tilt of the mirrors about "a direction perpendicular to a plane including the
  optical axis and the first scanning direction". The first scanning direction is the horizontal
  one, and the freeform surfaces have it as X. So the mirrors turn about y here. The sign of the
  turn is not said. The one used here is the one that gives the field of FIG. 11.
- The light runs backwards along z after an odd number of mirrors. There the radii and all freeform
  coefficients have the opposite sign of the printed ones.
- The patent suggests a round opening of 1 mm between M3 and lens L2. The stop is put on the first
  surface of L2 here. The numerical aperture at the light source was worked out from it.
