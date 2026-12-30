# Monocentric wide-angle lens, 4 elements, 70 mm

- lens: US9860443B2/table-2
- source: US9860443B2
- example: Table 2, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A monocentric wide-angle lens by the University of California from the patent "Monocentric lens
designs and associated imaging systems having wide field of view and high resolution". It has 4
elements with spherical surfaces only. The focal length is 70 mm. All surfaces are spheres around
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
- Image: surface 6, sphere with the radius -70.21316.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.91298 | 17.95482 | N-KZFS2 |  |
| 2 | 16.95816 | 16.95816 | S-FPL53 |  |
| 3 | infinity | 16.95816 | S-FPL53 | stop |
| 4 | -16.95816 | 17.95482 | N-KZFS2 |  |
| 5 | -34.91298 | 35.30018 | air |  |
| 6 | -70.21316 |  |  | image |

Materials are the glass names of the patent.

| material | 587.6 nm |
|---|---|
| N-KZFS2 | 1.55836 |
| S-FPL53 | 1.43875 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 35.30018 | mm | 0.1 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives glass names, not indices. The indices here are those at 0.5876 µm from the
  catalogs (N-KZFS2: Schott, S-FPL53: Ohara).
- The table was read by an AI from the text of the patent and traced before it was taken.
