# Monocentric lens for the short-wave infrared, 5 elements, 12 mm, f/1.19

- lens: US9860443B2/table-15
- source: US9860443B2
- example: Table 15, in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 1.19
- wavelength_um: 1.2
- reading: AI

## Description

A monocentric lens for the short-wave infrared by the University of California from the patent
"Monocentric lens designs and associated imaging systems having wide field of view and high
resolution". It has 5 elements with spherical surfaces only. The focal length is 12 mm at f/1.19.
All surfaces are spheres around one point, so the lens treats all directions alike and the image
lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 1.2 µm.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 8, sphere with the radius -11.97151.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.64853 | 6.08158 | M-FDS2 |  |
| 2 | 3.56694 | 3.56694 | K-GIR79 |  |
| 3 | infinity | 3.56694 | K-GIR79 | stop |
| 4 | -3.56694 | 2.1316 | K-PSFN215 |  |
| 5 | -5.69694 | 0.20974 | air |  |
| 6 | -5.90828 | 4.27312 | N-SF4 |  |
| 7 | -10.1814 | 1.79011 | air |  |
| 8 | -11.97151 |  |  | image |

Materials are the glass names of the patent.

| material | 1200 nm |
|---|---|
| M-FDS2 | 1.94688 |
| K-GIR79 | 1.82958 |
| K-PSFN215 | 2.08582 |
| N-SF4 | 1.72383 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.12 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 1.79011 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives glass names, not indices. The indices here are those at 1.2 µm from the catalogs
  (M-FDS2: Hoya, K-GIR79: Sumita, K-PSFN215: Sumita, N-SF4: Schott).
- With the catalog indices the focus of the middle rays lies 0.05 mm before the printed image
  sphere. The patent does not say which index data it used.
- The table was read by an AI from the text of the patent and traced before it was taken.
