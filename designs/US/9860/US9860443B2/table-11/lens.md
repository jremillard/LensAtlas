# Monocentric wide-angle lens, 5 elements, 12 mm

- lens: US9860443B2/table-11
- source: US9860443B2
- example: Table 11, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A monocentric wide-angle lens by the University of California from the patent "Monocentric lens
designs and associated imaging systems having wide field of view and high resolution". It has 5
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
- Image: surface 8, sphere with the radius -11.99654.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.04107 | 4.08409 | P-LASF47 |  |
| 2 | 2.95699 | 2.95699 | K-GFK68 |  |
| 3 | infinity | 2.95699 | K-GFK68 | stop |
| 4 | -2.95699 | 1.26003 | K-LASFN6 |  |
| 5 | -4.21702 | 0.35134 | air |  |
| 6 | -4.56835 | 3.30232 | N-KZFS11 |  |
| 7 | -7.87067 | 4.12587 | air |  |
| 8 | -11.99654 |  |  | image |

Materials are the glass names of the patent.

| material | 587.6 nm |
|---|---|
| P-LASF47 | 1.8061 |
| K-GFK68 | 1.5924 |
| K-LASFN6 | 1.804 |
| N-KZFS11 | 1.63775 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 4.12587 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives glass names, not indices. The indices here are those at 0.5876 µm from the
  catalogs (P-LASF47: Schott, K-GFK68: Sumita, K-LASFN6: Sumita, N-KZFS11: Schott).
- The table was read by an AI from the text of the patent and traced before it was taken.
