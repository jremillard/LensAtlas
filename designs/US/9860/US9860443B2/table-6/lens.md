# Monocentric wide-angle lens, 4 elements, 3 mm, f/1.71

- lens: US9860443B2/table-6
- source: US9860443B2
- example: Table 6, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 1.71
- wavelength_um: 0.5876
- reading: AI

## Description

A monocentric wide-angle lens by the University of California from the patent "Monocentric lens
designs and associated imaging systems having wide field of view and high resolution". It has 4
elements with spherical surfaces only. The focal length is 3 mm at f/1.71. All surfaces are spheres
around one point, so the lens treats all directions alike and the image lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.5876 µm.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 6, sphere with the radius -2.96994.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8989 | 1.1095 | POLYCARB |  |
| 2 | 0.7895 | 0.7895 | FF2 |  |
| 3 | infinity | 0.7895 | FF2 | stop |
| 4 | -0.7895 | 1.1095 | POLYCARB |  |
| 5 | -1.8989 | 1.07097 | air |  |
| 6 | -2.96994 |  |  | image |

Materials are the glass names of the patent.

| material | 587.6 nm |
|---|---|
| POLYCARB | 1.5855 |
| FF2 | 1.53256 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | lens table in text.md |
| image | image distance from the last surface, object at the printed distance |  | 1.07097 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives glass names, not indices. The indices here are those at 0.5876 µm from the
  catalogs (POLYCARB: usual value of polycarbonate, FF2: Hoya).
- The table was read by an AI from the text of the patent and traced before it was taken.
