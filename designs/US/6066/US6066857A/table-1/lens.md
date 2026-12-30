# Plastic lens of a hand-held code reader, 5 elements, 14 mm, f/5.6

- lens: US6066857A/table-1
- source: US6066857A
- example: Table I in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 14.0016
- f_number: 5.45
- magnification: -0.216025
- wavelength_um: 0.546
- reading: AI

## Description

A camera lens by Robotic Vision Systems, Inc. from the patent "Variable focus optical system". It
has 4 elements and 1 aspheric surface. The focal length is 14.0016 mm at f/5.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names the materials: polycarbonate, acrylic and BK7. The indices for 546 nm are taken
  from material tables (1.5901, 1.4938 and 1.5187). With them the printed focal length of 14.0016
  comes out as 14.002.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 42 from surface 1.
- Stop: surface 11.
- Aperture: 2.4 mm diameter at the stop.
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.524 | 1.590087 | plate |
| 2 | infinity | 16.3 | air |  |
| 3 | -79.8 | 2.2 | 1.590087 | element 1 |
| 4 | -14.42 | 8.28 | air | asphere |
| 5 | -8.98 | 2 | 1.590087 | element 2 |
| 6 | 3.67 | 0.355 | air |  |
| 7 | 6.8 | 2.2 | 1.493795 | element 3 |
| 8 | -10.06 | 0.85 | air |  |
| 9 | -117 | 1.8 | 1.493795 | element 4 |
| 10 | -4.5 | 0.6 | air |  |
| 11 | infinity | 0.45 | air | stop |
| 12 | infinity | 1.524 | 1.590087 | plate |
| 13 | infinity | 11.856 | air |  |
| 14 | infinity | 1 | 1.518721 | plate |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.8 | 1.518721 | plate |
| 17 | infinity | 1.1 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.602096E-04 | -8.809186E-07 | 6.144941E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.0016 | mm | 0.056 | printed | Table I 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.1 | mm | 0.06 | printed | Table I 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed by the program Zemax. The printed length of 53.339 from surface 1 to the image, the
  magnification of -0.216025 and the object distance of 42 follow too.
- Surface 12 is a window on which plates of different thickness turn into the light (Table II of the
  patent): plates of 0 to 6.48 mm polycarbonate move the sharp distance from 40 to 390 mm.
- US6098887A prints the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
