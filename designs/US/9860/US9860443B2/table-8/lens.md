# Monocentric lens for the far infrared, 4 elements, 12 mm, f/1.6

- lens: US9860443B2/table-8
- source: US9860443B2
- example: Table 8, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 1.6
- wavelength_um: 10.0
- reading: AI

## Description

A monocentric lens for the far infrared by the University of California from the patent "Monocentric
lens designs and associated imaging systems having wide field of view and high resolution". It has 4
elements with spherical surfaces only. The focal length is 12 mm at f/1.6. All surfaces are spheres
around one point, so the lens treats all directions alike and the image lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 µm.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 6, sphere with the radius -11.94606.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.0465 | 6.30297 | GERMANIUM |  |
| 2 | 4.74349 | 4.74349 | CDTE |  |
| 3 | infinity | 4.74349 | CDTE | stop |
| 4 | -4.74349 | 6.30297 | GERMANIUM |  |
| 5 | -11.0465 | 0.89959 | air |  |
| 6 | -11.94606 |  |  | image |

Materials are the glass names of the patent.

| material | 10000 nm |
|---|---|
| GERMANIUM | 4.0032 |
| CDTE | 2.6722 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 0.89959 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives glass names, not indices. The indices here are those at 10 µm from the catalogs
  (GERMANIUM: germanium at 10 µm, CDTE: cadmium telluride at 10 µm).
- The table was read by an AI from the text of the patent and traced before it was taken.
