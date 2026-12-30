# Monocentric wide-angle lens, 4 elements, 12 mm, f/1.71

- lens: US9860443B2/table-4
- source: US9860443B2
- example: Table 4, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 3
- object: finite
- focal_length_mm: 12
- f_number: 1.71
- wavelength_um: 0.55
- reading: AI

## Description

A monocentric wide-angle lens by the University of California from the patent "Monocentric lens
designs and associated imaging systems having wide field of view and high resolution". It has 4
elements with spherical surfaces only. The focal length is 12 mm at f/1.71. All surfaces are spheres
around one point, so the lens treats all directions alike and the image lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.55 µm.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 6, sphere with the radius -12.2708.

| position | focal length | F-number | object distance | d5 |
|---|---|---|---|---|
| 1 | 12 | 1.71 | 10000000000 | 2.92088 |
| 2 | 12 | 1.71 | 1000 | 3.06156 |
| 3 | 12 | 1.71 | 500 | 3.20318 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.06762 | 5.27607 | S-LAH79 |  |
| 2 | 3.79155 | 3.79155 | K-LASFN9 |  |
| 3 | infinity | 3.79155 | K-LASFN9 | stop |
| 4 | -3.79155 | 5.27607 | S-LAH79 |  |
| 5 | -9.06762 | d5 | air |  |
| 6 | -12.2708 |  |  | image |

Materials are the glass names of the patent.

| material | 550 nm |
|---|---|
| S-LAH79 | 2.0108 |
| K-LASFN9 | 1.81973 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | lens table in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.048 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives glass names, not indices. The indices here are those at 0.55 µm from the catalogs
  (S-LAH79: Ohara, K-LASFN9: Sumita).
- The table was read by an AI from the text of the patent and traced before it was taken.
