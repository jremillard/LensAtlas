# Monocentric wide-angle lens, 4 elements, f/1.71

- lens: US9860443B2/table-5
- source: US9860443B2
- example: Table 5, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- f_number: 1.71
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A monocentric wide-angle lens by the University of California from the patent "Monocentric lens
designs and associated imaging systems having wide field of view and high resolution". It has 4
elements with spherical surfaces only. All surfaces are spheres around one point, so the lens treats
all directions alike and the image lies on a sphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.5876 µm.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 1.803.
- Half field: 60 degrees.
- Image: surface 6, sphere with the radius -3.06122.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9619 | 1.1385 | POLYCARB |  |
| 2 | 0.8235 | 0.8235 | LLF8 |  |
| 3 | infinity | 0.8235 | LLF8 | stop |
| 4 | -0.8235 | 1.1385 | POLYCARB |  |
| 5 | -1.9619 | 1.09929 | air |  |
| 6 | -3.06122 |  |  | image |

Materials are the glass names of the patent.

| material | 587.6 nm |
|---|---|
| POLYCARB | 1.5855 |
| LLF8 | 1.53339 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface, object at the printed distance |  | 1.09929 | mm | 0.08 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A full field of 120 degrees is printed in the text.
- The table gives glass names, not indices. The indices here are those at 0.5876 µm from the
  catalogs (POLYCARB: usual value of polycarbonate, LLF8: Ohara).
- The patent calls it a lens of 3 mm focal length. From the table follows 3.06 mm, the printed
  radius of the image sphere.
- The entrance pupil is the focal length that follows from the table, 3.083 mm, divided by the
  printed F-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
