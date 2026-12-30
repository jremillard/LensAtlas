# Imaging spectrometer for aircraft, of two telescope mirrors, three mirrors and three curved prisms, infrared arm 0.95 to 2.5 um

- lens: US6288781B1/table-3-image-1
- source: US6288781B1
- example: TABLE 3, path to image 1
- type: imaging spectrometer
- elements: 12
- surfaces: sphere, conic, mirror, tilted and decentered
- materials: silica, fluorite, glass; index at one wavelength
- configurations: 1
- object: infinity
- f_number: 2.8
- wavelength_um: 1.6
- reading: AI

## Description

A camera for an aircraft that takes a strip of the ground and splits the light of every point into
its colors. Two mirrors (a telescope) picture the ground on a slit. Three more mirrors picture the
slit on a detector. In between the light goes through three prisms of silica with curved faces,
which spread the colors. A plate lets the infrared through to one detector and reflects the
visible light to another. This file has the infrared arm, where three lenses make the picture
smaller by a factor of 0.66. By Sira Electro-Optics, from the patent "Imaging spectrometer".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a separation along one common axis, a decentration and a tilt against this axis
  for each surface. A positive tilt turns the z axis towards +y. The shifts, tilts and distances
  here were calculated from these numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- The index is that at 1.6 um, for the materials that the patent names. The material names are in
  the remarks.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 20.
- Fields, field angle in deg as (x, y): (0, 20.0044), (7, 20.1425), (14, 20.566).
- Wavelengths: 1.6 um. The main one is 1.6 um.
- Image: surface 38, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -22.28 | air | stop, surface 1 in the patent |
| 2 | conic | 162.76 | -112.55 | mirror | telescope mirror, surface 2 in the patent |
| 3 | conic | 160.2 | 136.42 | mirror | telescope mirror, surface 3 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 160.21 | air | entrance slit of the spectrometer, surface 4 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -258.6 | 9.04 | 1.44342 | silica, surface 5 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -154.07 | 65.7 | air | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -212.92 | -7.24 | 1.44342 | silica, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | -357.38 | 200 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -400 | -199.6 | mirror | mirror, surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -185.01 | 197.41 | mirror | mirror, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | -400 | -185 | mirror | mirror, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | -241.3 | -25 | 1.44342 | silica, surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | -220.66 | -65 | air | surface 13 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | -3.5355339 | 1.44342 | color-splitting plate, let through here, silica, surface 14 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | sphere | infinity | -22.9809704 | air | surface 15 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | 0 | air | new axis for the lens group, surface 16 in the patent |
| 30 | sphere | infinity | -8.5 | air | surface 17 in the patent |
| 31 | sphere | -44 | -34.46 | 1.42579 | fluorite, surface 18 in the patent |
| 32 | sphere | -69.42 | -1.25 | air | surface 19 in the patent |
| 33 | sphere | -84.94 | -2.4 | 1.54258 | Schott LF8, surface 20 in the patent |
| 34 | sphere | -26.59 | -5.42 | air | surface 21 in the patent |
| 35 | sphere | -31.27 | -23.49 | 1.42579 | fluorite, surface 22 in the patent |
| 36 | sphere | -147.78 | -8.86 | air | surface 23 in the patent |
| 37 | coordinate break |  | 0 |  |  |
| 38 | sphere | infinity |  |  | image |

Materials are the index at 1.6 um.

| surface | K | A4 |
|---|---|---|
| 2 | 5.8109 | 0 |
| 3 | 0.18032 | 0 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | 19.59 | 0 | 0 | 0 | decenter first |
| 6 | 0 | -35.76 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 6.18 | 0 | 0 | 0 | decenter first |
| 10 | 0 | 139.16 | 0 | 0 | 0 | decenter first |
| 12 | 0 | -94.67 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -64.74 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -4.79 | 0 | 0 | 0 | decenter first |
| 18 | 0 | -6.2 | 0 | 0 | 0 | decenter first |
| 20 | 0 | -208.58 | 0 | 0 | 0 | decenter first |
| 22 | 0 | 88.98 | 0 | 0 | 0 | decenter first |
| 24 | 0 | -24.17 | -45 | 0 | 0 | decenter first |
| 26 | 0 | 3.5355339 | 0 | 0 | 0 | decenter first |
| 28 | 0 | 19.4454365 | 47.75 | 0 | 0 | decenter first |
| 37 | 0 | -0.68 | 0.28 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_telescope | focal length of the two telescope mirrors alone | paraxial | 56 | mm | 1.6 | printed | text: "a focal length of 56 mm" |

## Printed but not compared

- Reduction of the picture by 0.66 in the infrared arm: traced, the picture of the edge of the
  slit is 0.660 times as far from the middle as in the visible arm.
- Width of the slit 28 um, aperture f/2.8 at the slit. Traced: f/2.86.

## Notes

- Blur (rms diameter) at the wavelengths 0.95, 1.6, 2.5 um and the three fields: 9.2, 9.3, 9.4;
  10.5, 10.8, 11.0; 10.9, 12.4, 13.7 um. The detector has cells of 18.5 um.
- The spectrum on the detector: the middle of the slit is imaged at y = -1.02, 0.01, 1.86 mm for
  these wavelengths. All fields listed here fall on the straight slit; the angle y was calculated
  for that.
- The index of LF8 at 1.6 um was calculated from its index at the d line (1.56444) with the
  dispersion of the similar glass LF5. The indices of silica and fluorite are those of Malitson.
- The patent prints the numbers of the telescope mirrors as conic constants 5.8109 and 0.18032 and
  calls the shapes oblate spheroids. That is the sign of K used here.
- The two telescope mirrors have a focal length of 57.3 mm by the table. The printed 56 mm is
  probably a rounded design value. The tolerance allows for this.
- Single numbers in the columns tilt and decentration of TABLE 3 are decentrations. With them the
  light passes the slit and is sharp on the detector.
- The systems of TABLE 1 and TABLE 2 are left out. Traced with the printed numbers, their spectrum
  misses the middle of the detector by 13 and 5 mm and is blurred by about 0.09 mm, several cells
  of the detector. No single wrong number was found that explains it.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
