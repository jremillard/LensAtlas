# Monocentric wide-angle lens, 6 elements, 12 mm

- lens: US9860443B2/table-12
- source: US9860443B2
- example: Table 12, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A monocentric wide-angle lens by the University of California from the patent "Monocentric lens
designs and associated imaging systems having wide field of view and high resolution". It has 6
elements with spherical surfaces only. The focal length is 12 mm. All surfaces are spheres around
one point, so the lens treats all directions alike and the image lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.5876 µm.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image: surface 9, sphere with the radius -11.99063.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.86592 | 3.92922 | NBFD11 |  |
| 2 | 2.93671 | 2.93671 | K-GFK68 |  |
| 3 | infinity | 2.93671 | K-GFK68 | stop |
| 4 | -2.93671 | 1.27547 | K-LASFN17 |  |
| 5 | -4.21218 | 0.36698 | air |  |
| 6 | -4.57916 | 2.33722 | KZFS12 |  |
| 7 | -6.91638 | 3.07425 | air |  |
| 8 | -9.99063 | 2 | N-K5 |  |
| 9 | -11.99063 |  |  | image |

Materials are the glass names of the patent.

| material | 587.6 nm |
|---|---|
| NBFD11 | 1.78589 |
| K-GFK68 | 1.5924 |
| K-LASFN17 | 1.88298 |
| KZFS12 | 1.696 |
| N-K5 | 1.52249 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 2 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives glass names, not indices. The indices here are those at 0.5876 µm from the
  catalogs (NBFD11: Hoya, K-GFK68: Sumita, K-LASFN17: Sumita, KZFS12: Schott, N-K5: Schott).
- The table was read by an AI from the text of the patent and traced before it was taken.
