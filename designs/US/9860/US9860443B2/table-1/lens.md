# Monocentric wide-angle lens, 4 elements, 70 mm

- lens: US9860443B2/table-1
- source: US9860443B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 70
- f_number: 3.5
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
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 6, sphere with the radius -70.256.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.8 | 13.613 | S-NBH8 |  |
| 2 | 18.187 | 18.187 | F_SILICA |  |
| 3 | infinity | 18.187 | F_SILICA | stop |
| 4 | -18.187 | 15.191 | S-NBH8 |  |
| 5 | -33.378 | 36.878 | air |  |
| 6 | -70.256 |  |  | image |

Materials are the glass names of the patent.

| material | 587.6 nm |
|---|---|
| S-NBH8 | 1.72045 |
| F_SILICA | 1.45846 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70 | mm | 0.28 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 36.878 | mm | 0.1 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F/3.5 is printed in the text above the table.
- The table gives glass names, not indices. The indices here are those at 0.5876 µm from the
  catalogs (S-NBH8: Ohara, F_SILICA: Malitson 1965).
- The table was read by an AI from the text of the patent and traced before it was taken.
