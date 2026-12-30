# Projector for very short distances, 13 lenses and two mirror blocks, 116x

- lens: US12572063B2/example-2
- source: US12572063B2
- example: Example 2, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projector lens by Seiko Epson that throws a picture about 116 times larger than the display onto
a screen 20 cm away. Twelve lenses make a real image inside a block of plastic, where a flat face
reflects the light to the side. A second block has a concave mirror on its back; the light leaves
it through a small round face beside the path of the incoming light. A large aspheric lens stands
between this block and the screen. The display stands beside the axis. The rows run from the
display to the screen.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a list of distances and, for the places after the second mirror, coordinates
  from surface 32. At surface 29 the axis bends by 90 degrees. The shifts, tilts and distances
  here were calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 22 from surface 1.
- Stop: surface 15.
- Aperture: 28.8 mm diameter at the stop.
- Fields, object height in mm, as (x, y): (0, -1.38), (0, -8.34), (0, -18.77), (0, -4.86), (0,
  -11.81), (0, -15.29).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 40, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 37.3 | 1.5168 / 64.17 | glass block (prism), surface 1 in the patent |
| 2 | sphere | infinity | 0.7627 | air | surface 2 in the patent |
| 3 | sphere | 157.7371 | 10 | 1.9949 / 27.96 | surface 3 in the patent |
| 4 | sphere | -59.7632 | 4.440906 | air | surface 4 in the patent |
| 5 | sphere | -47.37529 | 10 | 2.0508 / 26.94 | surface 5 in the patent |
| 6 | sphere | -103.89113 | 7.276867 | air | surface 6 in the patent |
| 7 | sphere | -35.49424 | 3.259752 | 1.93723 / 32.32 | surface 7 in the patent |
| 8 | sphere | -63.50302 | 3.002572 | air | surface 8 in the patent |
| 9 | sphere | 103.13388 | 8.732663 | 1.65873 / 41.4 | surface 9 in the patent |
| 10 | sphere | -94.40586 | 0.5 | air | surface 10 in the patent |
| 11 | sphere | 89.94729 | 2 | 2.0508 / 26.94 | surface 11 in the patent |
| 12 | sphere | 37.4903 | 0.5 | air | surface 12 in the patent |
| 13 | sphere | 36.86363 | 20 | 1.44616 / 80.88 | surface 13 in the patent |
| 14 | sphere | -69.65825 | 30 | air | surface 14 in the patent |
| 15 | sphere | infinity | 134.97204 | air | stop, surface 15 in the patent |
| 16 | sphere | 105.41092 | 13.783413 | 1.46912 / 82.22 | surface 16 in the patent |
| 17 | sphere | 1094.72746 | 3.834971 | air | surface 17 in the patent |
| 18 | sphere | 137.2394 | 11.351333 | 1.98612 / 16.48 | surface 18 in the patent |
| 19 | sphere | -228.96975 | 12.674715 | air | surface 19 in the patent |
| 20 | sphere | -90.50307 | 17.528035 | 1.86915 / 18.09 | surface 20 in the patent |
| 21 | sphere | -301.24837 | 8.314561 | air | surface 21 in the patent |
| 22 | sphere | -97.26184 | 2 | 1.98612 / 16.48 | surface 22 in the patent |
| 23 | sphere | 137.98515 | 2 | air | surface 23 in the patent |
| 24 | sphere | 70.5056 | 10 | 1.45537 / 87.06 | surface 24 in the patent |
| 25 | sphere | 157.41492 | 79.583464 | air | surface 25 in the patent |
| 26 | even asphere | -27.5755 | 8 | 1.50919 / 56.32 | surface 26 in the patent |
| 27 | even asphere | -47.11522 | 9.521845 | air | surface 27 in the patent |
| 28 | even asphere | -140.46983 | 72 | 1.50919 / 56.32 | surface 28 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | -10.6066017 | mirror | flat mirror inside the glass, surface 29 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | even asphere | 230.59254 | -3 | air | surface 30 in the patent |
| 33 | even asphere | -54.82491 | -64 | 1.50919 / 56.32 | surface 31 in the patent |
| 34 | even asphere | 20.67261 | 24 | mirror | concave mirror inside the glass, surface 32 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | -44 | -44 | air | exit face, a sphere around a point on the axis, surface 33 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | even asphere | -131.10106 | 20 | 1.50919 / 56.32 | large lens, surface 34 in the patent |
| 39 | even asphere | -100 | 126 | air | surface 35 in the patent |
| 40 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 26 | -0.798335 | 1.571127E-06 | -5.227067E-10 | 4.752561E-13 | -3.805627E-17 |
| 27 | -0.793545 | -2.932391E-06 | 7.948796E-10 | -2.731021E-13 | 7.607665E-17 |
| 28 | -56.9419 | 8.694656E-07 | -1.457040E-10 | 3.119986E-14 | -2.617770E-18 |
| 32 | 0.741653 | -5.656628E-07 | 7.550079E-10 | -2.009279E-13 | 1.677154E-17 |
| 33 | -138.682 | -4.815839E-06 | 5.544913E-10 | 5.021641E-13 | -1.123307E-16 |
| 34 | -1.6373 | -1.617638E-06 | 2.867275E-10 | 5.726965E-14 | -2.044994E-17 |
| 38 | -0.494943 | 2.724492E-08 | -1.631719E-12 | 2.587226E-16 | -9.382203E-21 |
| 39 | -0.444886 | 3.262084E-07 | -2.720302E-11 | 1.045415E-15 | -5.756513E-21 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 29 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 31 | 0 | -10.6066017 | -45 | 0 | 0 | decenter first |
| 35 | 0 | -44 | 90 | 0 | 0 | decenter first |
| 37 | 0 | 31 | -90 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_edge | height on the screen of the outermost object point (0, -18.77), without sign |  | 2186.77 | mm | 8.7 | printed | Y column of the last surface, in text.md |

## Printed but not compared

- Curves of the aberrations: only as figures.
- Free radii of the other surfaces (column Y).

## Notes

- Real rays were traced in three dimensions from the display through the stop to the screen. The
  outermost point lands at 2185.1 mm (printed 2186.77). The magnification is 115.2 to 117.8 over
  the height of the display. With half of the aperture the blur is at most 4.9 mm on the screen.
- The full aperture is taken from the printed radius of the stop, 14.4 mm. It gives a numerical
  aperture of 0.20 at the display.
- The patent prints a radius of 0.00000 for flat surfaces.
- Exit face (surface 33): the patent places it by its vertex, turned by 90 degrees. Its center of
  curvature lies on the axis of the concave mirror. The light goes through the side of this
  sphere, far from the vertex, so a simulation must look for the crossing in the direction of
  travel.
- The thickness of surface 15 is printed as "134-97204" and read as 134.97204.
- Table row 33 to 35: the large lens is placed 55 mm from the concave mirror.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
