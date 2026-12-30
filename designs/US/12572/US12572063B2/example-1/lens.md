# Projector for very short distances, 12 lenses and two mirror blocks, 117x

- lens: US12572063B2/example-1
- source: US12572063B2
- example: Example 1, in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projector lens by Seiko Epson that throws a picture about 117 times larger than the display onto
a screen 20 cm away. Twelve lenses make a real image inside a block of plastic, where a flat face
reflects the light to the side. A second block has a concave mirror on its back; the light leaves
it through a small round face beside the path of the incoming light. The display stands beside the
axis. The rows run from the display to the screen.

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
- Aperture: 34 mm diameter at the stop.
- Fields, object height in mm, as (x, y): (0, -1.38), (0, -8.28), (0, -15.18), (0, -4.83), (0,
  -11.73).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 38, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 37.3 | 1.5168 / 64.17 | glass block (prism), surface 1 in the patent |
| 2 | sphere | infinity | 0.409841 | air | surface 2 in the patent |
| 3 | sphere | -590.67796 | 10 | 1.6015 / 58.49 | surface 3 in the patent |
| 4 | sphere | -42.72242 | 3 | air | surface 4 in the patent |
| 5 | even asphere | -31.66863 | 2 | 2.0011 / 28.26 | surface 5 in the patent |
| 6 | even asphere | -61.151 | 0.5 | air | surface 6 in the patent |
| 7 | sphere | 144.2152 | 2 | 2.001 / 29.13 | surface 7 in the patent |
| 8 | sphere | 122.54476 | 0.5 | air | surface 8 in the patent |
| 9 | sphere | 90.65158 | 7.654132 | 1.50504 / 72.69 | surface 9 in the patent |
| 10 | sphere | 654.66116 | 0.5 | air | surface 10 in the patent |
| 11 | sphere | 112.2263 | 2 | 1.87932 / 36.94 | surface 11 in the patent |
| 12 | sphere | 76.00335 | 1.535871 | air | surface 12 in the patent |
| 13 | sphere | 92.61405 | 20 | 1.48077 / 78.39 | surface 13 in the patent |
| 14 | sphere | -46.55932 | 80 | air | surface 14 in the patent |
| 15 | sphere | infinity | 78.806011 | air | stop, surface 15 in the patent |
| 16 | even asphere | 68.28008 | 7.570544 | 1.5094 / 56.47 | surface 16 in the patent |
| 17 | even asphere | 94.93422 | 71.132325 | air | surface 17 in the patent |
| 18 | sphere | -1518.99365 | 19.999983 | 2.0025 / 19.32 | surface 18 in the patent |
| 19 | sphere | -155.81886 | 17.456943 | air | surface 19 in the patent |
| 20 | sphere | 71.47955 | 30 | 1.52987 / 45.9 | surface 20 in the patent |
| 21 | sphere | -121.50056 | 1.883188 | air | surface 21 in the patent |
| 22 | sphere | -101.70642 | 2 | 2.0027 / 19.32 | surface 22 in the patent |
| 23 | sphere | 82.52373 | 31.678777 | air | surface 23 in the patent |
| 24 | sphere | -105.69324 | 4.989296 | 1.437 / 95.1 | surface 24 in the patent |
| 25 | sphere | -89.28078 | 17.118289 | air | surface 25 in the patent |
| 26 | even asphere | -23.55002 | 8 | 1.5094 / 56.47 | surface 26 in the patent |
| 27 | even asphere | -165.75191 | 43.658778 | air | surface 27 in the patent |
| 28 | even asphere | -100 | 72 | 1.5094 / 56.47 | surface 28 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | -10.6066017 | mirror | flat mirror inside the glass, surface 29 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | even asphere | 2014.46301 | -3.472339 | air | surface 30 in the patent |
| 33 | even asphere | -138.80012 | -64 | 1.5094 / 56.47 | surface 31 in the patent |
| 34 | even asphere | 33.36242 | 44.679 | mirror | concave mirror inside the glass, surface 32 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | -80 | -80 | air | exit face, a sphere around a point on the axis, surface 33 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 3.694405E-06 | -8.028217E-09 | 6.506012E-12 | -1.527956E-15 |
| 6 | -1 | 7.654845E-06 | -6.949011E-09 | 8.188260E-12 | -2.860017E-15 |
| 16 | -1 | 2.143317E-06 | 1.366512E-09 | -1.450751E-13 | 1.382604E-16 |
| 17 | -1 | 2.748365E-06 | 1.549676E-09 | 1.723083E-13 | 1.058483E-16 |
| 26 | -1.13381 | 4.559836E-06 | -3.539447E-09 | 1.671317E-12 | -2.300276E-16 |
| 27 | -59.5863 | -4.700304E-06 | 1.031617E-09 | -2.694510E-13 | 5.580673E-17 |
| 28 | -10.7464 | 2.368596E-06 | -7.978636E-10 | 1.397035E-13 | -9.252121E-18 |
| 32 | -1.11504e+43 | -2.160545E-06 | 1.808458E-09 | -3.726332E-13 | 2.502569E-17 |
| 33 | -48.6632 | -2.274983E-06 | 7.397958E-10 | 8.793392E-15 | -1.526273E-18 |
| 34 | -1.09822 | -1.576180E-06 | 1.305372E-10 | 2.869818E-14 | -3.836358E-18 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 29 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 31 | 0 | -10.6066017 | -45 | 0 | 0 | decenter first |
| 35 | 0 | -80 | 90 | 0 | 0 | decenter first |
| 37 | 0 | 156.321 | -90 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_edge | height on the screen of the outermost object point (0, -15.18), without sign |  | 1773.613 | mm | 7.1 | printed | Y column of the last surface, in text.md |

## Printed but not compared

- Curves of the aberrations: only as figures.
- Free radii of the other surfaces (column Y).

## Notes

- Real rays were traced in three dimensions from the display through the stop to the screen. The
  outermost point lands at 1768.6 mm (printed 1773.61). The magnification is 116.5 to 116.6 over
  the height of the display. With half of the aperture the blur is at most 1.3 mm on the screen.
- The full aperture is taken from the printed radius of the stop, 17 mm. It gives a numerical
  aperture of 0.22 at the display.
- The patent prints a radius of 0.00000 for flat surfaces.
- Exit face (surface 33): the patent places it by its vertex, turned by 90 degrees. Its center of
  curvature lies on the axis of the concave mirror. The light goes through the side of this
  sphere, far from the vertex, so a simulation must look for the crossing in the direction of
  travel.
- **The sign of A4 of surface 26 in the patent is wrong.** Printed is -4.559836E-06; the table
  here has the plus sign. As printed, the picture is blurred by up to 59 mm and distorted by a
  third. A search over all numbers of the table asks for +4.54E-06 at this place, and then every
  point is sharp.
- The conic constant of surface 30, -1.115E+43, is printed like this. With it the surface is flat
  apart from its aspheric terms.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
