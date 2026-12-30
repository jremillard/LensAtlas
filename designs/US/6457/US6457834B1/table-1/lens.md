# Projection optics for a thin waveguide screen, 78 degrees grazing

- lens: US6457834B1/table-1
- source: US6457834B1
- example: Table 1, a Zemax listing
- type: projection
- elements: 15
- surfaces: sphere, even asphere, anamorphic asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- wavelength_um: 0.58756
- reading: AI

## Description

The optics behind a flat wall-size television made of stacked glass sheets (Scram Technologies).
The picture falls on the thin panel almost along its surface, 78 degrees from straight on, and
would come out stretched four times. Three groups of lenses, some of them bent differently along
and across and all used beside their axis, and a big curved mirror squeeze the picture beforehand,
so that it is a sharp, true rectangle of 73 x 55 cm on the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The table is a listing of the program Zemax with its own coordinate breaks. Here the breaks
  between two surfaces were joined into one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ + A12 r¹²
  + A14 r¹⁴, with c = 1/radius.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Field (x, y): a point of the object, in mm.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 0 from surface 1.
- Stop: -10000 in front of surface 1. The listing puts the stop 10000 mm behind the object, so the middle rays start parallel to the axis.
- Numerical aperture at the object 0.175.
- Fields, object height in mm as (x, y): (0, 0), (0, 3), (0, -3), (0, 6), (0, -6), (8, 0), (8, 6),
  (8, -6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 35, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 90 | 1.84666 / 23.62 | surface 2 of the Zemax listing |
| 2 | sphere | infinity | 12.3696008 | air | surface 3 of the Zemax listing |
| 3 | coordinate break | | 0 | | |
| 4 | sphere | -193.9193 | 3 | 1.59048 / 30.87 | surface 6 of the Zemax listing |
| 5 | even asphere | 77.12215 | 1.5 | air | surface 7 of the Zemax listing |
| 6 | sphere | 218.4338 | 19 | 1.52512 / 55.95 | surface 8 of the Zemax listing |
| 7 | even asphere | -52.84822 | 0.5 | air | surface 9 of the Zemax listing |
| 8 | even asphere | 49.08624 | 18.5 | 1.52512 / 55.95 | surface 10 of the Zemax listing |
| 9 | sphere | -67.60375 | 2.481307 | air | surface 11 of the Zemax listing |
| 10 | even asphere | 74.80689 | 4 | 1.59048 / 30.87 | surface 12 of the Zemax listing |
| 11 | sphere | 40.09159 | 1.066642 | air | surface 13 of the Zemax listing |
| 12 | even asphere | 60.42716 | 5 | 1.52512 / 55.95 | surface 14 of the Zemax listing |
| 13 | sphere | 47.51392 | 75.837906 | air | surface 15 of the Zemax listing |
| 14 | coordinate break | | 0 | | |
| 15 | anamorphic asphere | y: infinity, x: -387.32209 | 4.5 | 1.49176 / 57.44 | surface 24 of the Zemax listing |
| 16 | even asphere | 350.0003 | 7.5 | air | surface 25 of the Zemax listing |
| 17 | anamorphic asphere | y: infinity, x: 127.25182 | 4.5 | 1.59048 / 30.87 | surface 26 of the Zemax listing |
| 18 | even asphere | 83.47696 | 82.8811719 | air | surface 27 of the Zemax listing |
| 19 | coordinate break | | 0 | | |
| 20 | anamorphic asphere | y: infinity, x: 183.73015 | 17 | 1.59048 / 30.87 | surface 30 of the Zemax listing |
| 21 | even asphere | -498.0031 | 7.5 | air | surface 31 of the Zemax listing |
| 22 | anamorphic asphere | y: 328.9291, x: infinity | 32 | 1.49176 / 57.44 | surface 32 of the Zemax listing |
| 23 | even asphere | -211.3969 | 193.568498 | air | surface 33 of the Zemax listing |
| 24 | coordinate break | | 0 | | |
| 25 | anamorphic asphere | y: infinity, x: -52.407587 | 11.875 | 1.49176 / 57.44 | surface 36 of the Zemax listing |
| 26 | anamorphic asphere | y: infinity, x: 360.14619 | 20 | air | surface 37 of the Zemax listing |
| 27 | anamorphic asphere | y: infinity, x: -52.407587 | 11.875 | 1.49176 / 57.44 | surface 38 of the Zemax listing |
| 28 | anamorphic asphere | y: infinity, x: 360.14619 | 10 | air | surface 39 of the Zemax listing |
| 29 | anamorphic asphere | y: infinity, x: 111.4054 | -5 | 1.59048 / 30.87 | surface 40 of the Zemax listing |
| 30 | even asphere | 400 | 678.1937609 | air | surface 41 of the Zemax listing |
| 31 | coordinate break | | 0 | | |
| 32 | anamorphic asphere | y: -6038.072, x: -1988.3354 | -336.441595 | mirror | surface 44 of the Zemax listing |
| 33 | coordinate break | | 0 | | |
| 34 | sphere | infinity | -12.7 | 1.49176 / 57.44 | surface 48 of the Zemax listing |
| 35 | sphere | infinity | | | surface 49 of the Zemax listing, image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | -7.636595E-06 | 8.238950E-09 | -6.492710E-12 | 3.856452E-15 | -1.489725E-18 | 1.940470E-22 |
| 7 | 0 | 1.154050E-06 | -6.521277E-10 | 4.191924E-13 | 5.800977E-17 | -2.379868E-19 | 1.855236E-22 |
| 8 | 0 | -6.661635E-06 | -2.917785E-09 | 4.071071E-12 | -1.311845E-15 | 0 | 0 |
| 10 | 0 | -2.304657E-06 | 4.995890E-09 | 7.745127E-13 | -1.929905E-15 | 0 | 0 |
| 12 | 0 | 8.798681E-06 | -2.220408E-09 | -3.193665E-12 | 0 | 0 | 0 |
| 16 | 0 | -2.843900E-07 | 1.441791E-10 | -4.373140E-14 | 5.161147E-18 | 0 | 0 |
| 18 | 0 | 1.783007E-06 | -6.824875E-10 | 3.523530E-13 | -6.940471E-17 | 0 | 0 |
| 21 | 0 | -2.307170E-08 | 1.894084E-12 | -1.519256E-16 | 0 | 0 | 0 |
| 23 | 0 | 2.697900E-09 | -2.724403E-14 | 8.967974E-17 | 0 | 0 | 0 |
| 30 | 0 | -2.149006E-08 | 2.366510E-13 | -1.724713E-18 | 5.249681E-24 | 0 | 0 |

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 | -267.039 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | -0.73068 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 20 | -0.431007 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | -1.06699 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 27 | -1.06699 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 29 | -8.32208 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 32 | -5.55002 | 153.14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 14.229018 | 4.047402 | 0 | 0 | decenter first |
| 14 | 0 | -18.6999455 | -51.963548 | 0 | 0 | decenter first |
| 19 | 0 | -27.866761 | 12.890488 | 0 | 0 | decenter first |
| 24 | 0 | 217.5449733 | 18.9884647 | 0 | 0 | decenter first |
| 31 | 0 | -85.2330829 | 4.6210473 | 0 | 0 | decenter first |
| 33 | 0 | -82.0398806 | 84.5 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| aspect_ratio | magnification along y divided by the magnification along x, from the middle rays | object points (0, 6), (0, -6) and (8, 0), (-8, 0) | 1 | | 0.03 | printed | text: the aspect ratio of the source is kept, distortion below 2 percent |
| incidence_angle | angle of the middle ray to the normal of the panel, in the air in front of it | object point (0, 0) | 78 | deg | 2.5 | printed | text: approximately 78 degrees |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Traced: a source of 16 x 12 mm (its diameter in the table is 19.95 mm) gives a picture of about
  732 x 550 mm on the panel. The points have rms diameters of 1.3 to 1.7 mm at the full aperture.
  The picture lies 8 mm off the middle of the last surface.
- The size of the stop in the listing, 3554.857 mm at a distance of 10000 mm, gives the numerical
  aperture.
- The patent prints only names of the materials: SFL57, polystyrene, ZEON480R and acrylic. The
  numbers here are common catalog values for them. The wavelength is not printed either.
- A few surfaces of the listing without effect are left out: two dummy planes (16 and the toroid
  21) and the stop plane. The last surface lies inside the panel, which starts one surface before.
- Surface 41 lies in front of surface 40 at the vertices (thickness -5). The light passes 215 mm
  beside the axis, where the element has a thickness of its own. The same holds for the other
  negative thicknesses.
- The lenses are cut pieces: the listing prints rectangular openings, for example 80 x 100 mm, 35
  mm beside the axis, for the second group.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
