# Mirror lens 149 mm F/1.35 for a night sight with an image intensifier

- lens: US5729376A/table-1
- source: US5729376A
- example: TABLE 1 and TABLE 2
- type: telescope objective
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 148.997
- f_number: 1.35
- half_field_deg: 3.36
- wavelength_um: 0.72127
- reading: AI

## Description

A very fast mirror lens for a night sight, with an image intensifier tube as the sensor. The light
passes the outer ring of a large weak lens, is reflected by a ring-shaped aspheric mirror, returns
to the inner ring of the same lens, which has a silvered back, and goes on through a cemented
triplet and a field lens. A color filter on the front of the triplet sends the light of a laser
rangefinder back into the hole of the large lens, to a second focus. This file has the path of the
visible and near infrared light. By the US Army, from the patent "Catadioptric multi-functional
optical assembly".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 721.27 nm, the reference wavelength of the patent. The glass names are in
  the remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, the silvered inner ring.
- Aperture: entrance pupil diameter 110 mm.
- Field: half field 3.36 degrees.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -1887.53896 | 8 | 1.51252 | main lens, outer ring, BK7 |
| 2 | sphere | -969.23662 | 55 | air | main lens, outer ring |
| 3 | even asphere | -331.32858 | -55 | mirror | ring-shaped main mirror, metal |
| 4 | sphere | -969.23662 | -8 | 1.51252 | main lens, inner ring, BK7 |
| 5 | sphere | -1887.53896 | 8 | mirror | main lens, inner ring, silvered back |
| 6 | sphere | -969.23661 | 28 | air | main lens, inner ring |
| 7 | sphere | -166.5364 | 7.131938 | 1.6174 | L2, SK15 |
| 8 | sphere | -66.40878 | 3.5 | 1.67154 | L3, LAKN12 |
| 9 | sphere | 45.89782 | 16.02509 | 1.61501 | L4, SK16 |
| 10 | sphere | -87.61803 | 37.61052 | air | L4 |
| 11 | sphere | 48.93864 | 4.707508 | 1.48377 | field lens, FK5 |
| 12 | sphere | 88.64893 | 15.601136 | air | field lens |
| 13 | sphere | infinity |  |  | image |

Materials are the index alone, at 721.27 nm. The patent prints the index at four more wavelengths in
TABLE 3.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.705975 | 7.14978E-09 | -2.1154E-12 | 8.50727E-16 | -1.00691E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 721.27 nm | 148.997 | mm | 0.596 | printed | TABLE 4 |
| bf | back focus | 721.27 nm, paraxial | 15.4812 | mm | 0.05 | printed | TABLE 4 |
| f_number | F-number | focal length divided by the entrance pupil of 110 mm | 1.3545 |  | 0.006 | printed | TABLE 4 |
| y1 | image height | half field 3.36 degrees, paraxial | 8.7477 | mm | 0.05 | printed | TABLE 4 |

## Printed but not compared

- Transmission of each surface (TABLE 5) and the contrast (MTF): only in percent of a figure or for
  coatings.

## Notes

- TABLE 1 prints the first radius as +1887.53896. The minus sign is lost. With -1887.53896 the lens
  is the same for the light coming in and for the light at the silvered back (surface 13 of the
  patent, -1887.53896), and the focal length is 148.997 mm, the back focus 15.481 mm and the
  entrance pupil lies 160.67 mm behind the first surface, all as printed in TABLE 4. With the plus
  sign they would be 152.98, 3.10 and 176.03 mm.
- The last thickness is the printed 15.601 mm. The patent moved the image plane by 0.12 mm from the
  paraxial focus.
- The glass names SK15 and SK16 are printed as "SKI5" and "SKI6" in TABLE 1. TABLE 3 has them right.
- The second path, for a laser at 1.54 um, is reflected at the front of the triplet (surface 7) and
  has its focus near the vertex of the large lens. The patent does not print that distance, so it
  has no file.
- The light uses only rings of the large lens and of the main mirror. The middle, 69.6 mm wide, is
  dark.
- The table was read by an AI from the text of the patent and traced before it was taken.
