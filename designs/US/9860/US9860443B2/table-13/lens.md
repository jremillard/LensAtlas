# Monocentric underwater lens, 5 elements

- lens: US9860443B2/table-13
- source: US9860443B2
- example: Table 13, in text.md
- type: underwater lens
- elements: 5
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- f_number: 1.79
- half_field_deg: 60
- wavelength_um: 0.46
- reading: AI

## Description

A monocentric underwater lens by the University of California from the patent "Monocentric lens
designs and associated imaging systems having wide field of view and high resolution". It has 5
elements with spherical surfaces only. All surfaces are spheres around one point, so the lens treats
all directions alike and the image lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.46 µm.

## System

- Object at infinity.
- Stop: surface 3.
- F-number 1.79 (focal length divided by entrance pupil diameter).
- Half field: 60 degrees.
- Image: surface 8, sphere with the radius -12.04828.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.04301 | 3.48922 | TAFD30 |  |
| 2 | 2.55379 | 2.55379 | N-LAF21 |  |
| 3 | infinity | 2.55379 | N-LAF21 | stop |
| 4 | -2.55379 | 1.45045 | LASF35 |  |
| 5 | -4.00424 | 0.1555 | air |  |
| 6 | -4.15974 | 2.61865 | K-GIR79 |  |
| 7 | -6.7784 | 5.26988 | air |  |
| 8 | -12.04828 |  |  | image |

Materials are the glass names of the patent.

| material | 460 nm |
|---|---|
| TAFD30 | 1.90401 |
| N-LAF21 | 1.80398 |
| LASF35 | 2.05687 |
| K-GIR79 | 1.88481 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface, object at the printed distance |  | 5.26988 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F/1.79 on the image side and a full field of 120 degrees are printed in the text above the table.
- The table gives glass names, not indices. The indices here are those at 0.46 µm from the catalogs
  (TAFD30: Hoya, N-LAF21: Schott, LASF35: Schott, K-GIR79: Sumita).
- The water in front of the lens is taken with an index of 1.3438.
- The patent does not print the focal length. The printed radius of the image sphere, 12.05 mm, is
  the focal length for angles in the water; seen from air it would be 8.98 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
