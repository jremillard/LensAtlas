# Camera lens with four elements, 10 mm F/3.33, 27 x 20 degrees

- lens: US5973858A/master-lens
- source: US5973858A
- example: numerical data of the master lens
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 10
- half_field_deg: 16.7
- wavelength_um: 0.58756
- reading: AI

## Description

An ordinary small camera lens for a video sensor. The patent puts converters of curved mirrors in
front of it, see the embodiments 1 to 3. By Canon, from the patent "Reflecting optical system and
optical apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one.
- The patent gives the place of every surface along the axis. The distances here were calculated
  from these numbers.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.2), (0, -10.2), (13.5, 0), (13.5, 10.2),
  (13.5, -10.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.5 | air | stop, surface 1 in the patent |
| 2 | sphere | 4.773 | 1.8 | 1.7725 / 49.6 | surface 2 in the patent |
| 3 | sphere | -24.372 | 0.9 | air | surface 3 in the patent |
| 4 | sphere | -6.775 | 0.5 | 1.80518 / 25.43 | surface 4 in the patent |
| 5 | sphere | 4.878 | 1 | air | surface 5 in the patent |
| 6 | sphere | -10.322 | 2 | 1.804 / 46.57 | surface 6 in the patent |
| 7 | sphere | -6.419 | 0.2 | air | surface 7 in the patent |
| 8 | sphere | 10.815 | 2.2 | 1.7725 / 49.6 | surface 8 in the patent |
| 9 | sphere | -37.758 | 1 | air | surface 9 in the patent |
| 10 | sphere | infinity | 4 | 1.51633 / 64.15 | surface 10 in the patent |
| 11 | sphere | infinity | 2 | air | surface 11 in the patent |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y1 | half of the picture along y, half the distance between the y of the two middle rays | fields (0, 10.2) and (0, -10.2) | 1.8 | mm | 0.09 | printed | head of the table |
| x1 | half of the picture along x, x of the middle ray | field (13.5, 0) | 2.4 | mm | 0.12 | printed | head of the table |

## Printed but not compared

- Nothing else.

## Notes

- The radius of surface 6 is printed 0.322. The same block has -10.322 in the other tables, and
  this is used.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.002 to 0.007 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
