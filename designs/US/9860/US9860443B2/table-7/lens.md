# Monocentric lens for the middle infrared, 4 elements, 12 mm

- lens: US9860443B2/table-7
- source: US9860443B2
- example: Table 7, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 1.5
- wavelength_um: 4.0
- reading: AI

## Description

A monocentric lens for the middle infrared by the University of California from the patent
"Monocentric lens designs and associated imaging systems having wide field of view and high
resolution". It has 4 elements with spherical surfaces only. The focal length is 12 mm. All surfaces
are spheres around one point, so the lens treats all directions alike and the image lies on a
sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 4 µm.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 6, sphere with the radius -11.98212.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.0488 | 5.94728 | ZNS_BROAD |  |
| 2 | 4.10158 | 4.10158 | AGCL |  |
| 3 | infinity | 4.10158 | AGCL | stop |
| 4 | -4.10158 | 5.94728 | ZNS_BROAD |  |
| 5 | -10.0488 | 1.93327 | air |  |
| 6 | -11.98212 |  |  | image |

Materials are the glass names of the patent.

| material | 4000 nm |
|---|---|
| ZNS_BROAD | 2.2523 |
| AGCL | 1.9979 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 1.93327 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F/1.5 is printed in the text above the table.
- The table gives glass names, not indices. The indices here are those at 4 µm from the catalogs
  (ZNS_BROAD: zinc sulfide at 4 µm, AGCL: silver chloride at 4 µm).
- The table was read by an AI from the text of the patent and traced before it was taken.
