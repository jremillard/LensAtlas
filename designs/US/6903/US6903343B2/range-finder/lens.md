# US6903343B2: Folded telescope of a laser range finder, 110 mm, F/1.68

- lens: US6903343B2/range-finder
- source: US6903343B2
- example: Tables 26 to 32, in text.md
- type: infrared telescope
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: index
- configurations: 1
- object: infinity
- focal_length_mm: 110.198
- f_number: 1.68
- half_field_deg: 0.0573
- wavelength_um: 1.57, 1.54, 1.58
- reading: AI

## Description

Receives the laser echo at 1.54 to 1.58 um. It uses the front mirrors of the heat camera. The coated
front of the relay lens reflects the light, three flat mirrors fold it, and two silicon lenses put
it on a small detector.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 1.57 um, the main wavelength of the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.0573 degrees.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 76.2 | air | surface 1 in the patent |
| 2 | even asphere | -236.797214 | -68.58 | mirror | surface 2 in the patent |
| 3 | even asphere | -414.972972 | 43.18 | mirror | surface 3 in the patent, stop |
| 4 | sphere | 88.9 | -40.64 | mirror | surface 4 in the patent |
| 5 | sphere | infinity | 42.60342 | mirror | surface 5 in the patent |
| 6 | sphere | 17.8988555 | 2.54 | 3.476107 | Silicon, surface 7 in the patent |
| 7 | sphere | 20.3283619 | 10.22858 | air | surface 8 in the patent |
| 8 | sphere | infinity | -19.05 | mirror | surface 9 in the patent |
| 9 | sphere | infinity | 57.16016 | mirror | surface 11 in the patent |
| 10 | sphere | 12.5359952 | 2.54 | 3.476107 | Silicon, surface 13 in the patent |
| 11 | sphere | 18.5596756 | 8.85037143 | air | surface 14 in the patent |
| 12 | sphere | infinity | 0.508 | 1.745889 | Sapphire, surface 15 in the patent |
| 13 | sphere | infinity | 1.016 | air | surface 16 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are the index at the main wavelength. The remarks name the material.

| surface | K | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|
| 2 | -1.71138 | 7.81079515E-09 | -2.20302203E-10 | 4.95956491E-12 | -3.41807972E-14 |
| 3 | 0 | 3.08940027E-07 | 1.20705446E-08 | -1.86223817E-09 | 1.12096013E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 110.198 | mm | 0.441 | printed | table, 4.3385 inch |
| image | distance from the last surface to the image |  | 1.016 | mm | 0.1 | printed | table, 0.04 inch |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the thickness of the sapphire plate (surface 15) is printed as 0.20000000 inch. With
  0.02, as in the other tables, the length up to the back of the plate is the printed 4.5488 inch
  and the image lies at the printed 0.04 inch behind it; as printed it would lie 0.06 inch in front.
- The flat mirrors are tilted in the patent (45 degrees; 35, 20 and 55 degrees in the range finder).
  Here they stand straight in the axis, which changes nothing for the lens itself but would block
  the light in a real build.
- The patent gives inches. All lengths were multiplied by 25.4 and the aspheric terms turned into
  mm.
- The middle of the beam is blocked: a disc of 1.2 inch (30.5 mm) diameter in front of surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
