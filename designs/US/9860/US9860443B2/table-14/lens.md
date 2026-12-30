# Monocentric lens for a night vision device, 5 elements, 16 mm, f/1.2

- lens: US9860443B2/table-14
- source: US9860443B2
- example: Table 14, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 1.2
- half_field_deg: 60
- wavelength_um: 0.7
- reading: AI

## Description

A monocentric lens for a night vision device by the University of California from the patent
"Monocentric lens designs and associated imaging systems having wide field of view and high
resolution". It has 5 elements with spherical surfaces only. The focal length is 16 mm at f/1.2. All
surfaces are spheres around one point, so the lens treats all directions alike and the image lies on
a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.7 µm.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image: surface 8, sphere with the radius -15.972.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.213 | 7.2 | K-PSFN173 |  |
| 2 | 5.014 | 5.014 | K-GIR79 |  |
| 3 | infinity | 5.014 | K-GIR79 | stop |
| 4 | -5.014 | 2.766 | K-PSFN173 |  |
| 5 | -7.78 | 0.265 | air |  |
| 6 | -8.045 | 5.49 | KZFS12 |  |
| 7 | -13.535 | 2.438 | air |  |
| 8 | -15.972 |  |  | image |

Materials are the glass names of the patent.

| material | 700 nm |
|---|---|
| K-PSFN173 | 2.12078 |
| K-GIR79 | 1.84794 |
| KZFS12 | 1.68754 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.16 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 2.438 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A full field of 120 degrees is printed in the text.
- The table gives glass names, not indices. The indices here are those at 0.7 µm from the catalogs
  (K-PSFN173: Sumita, K-GIR79: Sumita, KZFS12: Schott).
- With the catalog indices the focus of the middle rays lies 0.07 mm before the printed image
  sphere. The patent does not say which index data it used.
- The table was read by an AI from the text of the patent and traced before it was taken.
