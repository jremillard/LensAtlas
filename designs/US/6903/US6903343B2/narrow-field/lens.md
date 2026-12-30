# US6903343B2: Folded infrared telescope, narrow field, 264 mm, F/4.03

- lens: US6903343B2/narrow-field
- source: US6903343B2
- example: Tables 3 to 9, in text.md
- type: infrared telescope
- elements: 12
- surfaces: sphere, even asphere, mirror
- materials: index
- configurations: 1
- object: infinity
- focal_length_mm: 264.432
- f_number: 4.03
- half_field_deg: 2.45
- wavelength_um: 4.3, 3.6, 5.1
- reading: AI

## Description

A heat camera telescope for a laser designator. A mirror telescope in front, then a group of lenses
of calcium fluoride and zinc selenide that makes the picture on a cooled detector. The same mirrors
serve the visible-spot camera and the range finder.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 4.3 um, the main wavelength of the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.45 degrees.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 76.2 | air | surface 1 in the patent |
| 2 | even asphere | -236.797214 | -68.58 | mirror | surface 2 in the patent |
| 3 | even asphere | -414.972972 | 43.18 | mirror | surface 3 in the patent |
| 4 | sphere | 88.9 | 2.54 | 1.406725 | CaF2, surface 4 in the patent |
| 5 | sphere | 315.464863 | 11.8803445 | air | surface 5 in the patent |
| 6 | sphere | 640.53263 | 2.54 | 2.432024 | ZnSe, surface 6 in the patent |
| 7 | sphere | 63.1424701 | 11.43 | air | surface 7 in the patent |
| 8 | sphere | -14.9414164 | 3.81 | 2.432024 | ZnSe, surface 8 in the patent |
| 9 | even asphere | -13.0228127 | 30.48 | air | surface 9 in the patent |
| 10 | sphere | 18.6912928 | 5.08 | 2.432024 | ZnSe, surface 10 in the patent |
| 11 | even asphere | 70.9276938 | 0.254 | air | surface 11 in the patent |
| 12 | sphere | 10.6783998 | 2.54 | 1.406725 | CaF2, surface 12 in the patent |
| 13 | sphere | 6.858 | 6.35 | air | surface 13 in the patent |
| 14 | sphere | infinity | 0.508 | 2.512965 | AMTIR-1, surface 14 in the patent |
| 15 | sphere | infinity | 3.556 | 2.512965 | AMTIR-1, surface 15 in the patent |
| 16 | sphere | infinity | 0.563118 | air | surface 16 in the patent |
| 17 | sphere | infinity | 0.508 | 1.661534 | Sapphire, surface 17 in the patent |
| 18 | sphere | infinity | 0.889 | air | surface 18 in the patent |
| 19 | sphere | infinity | 0 | air | surface 19 in the patent, stop |
| 20 | sphere | infinity | 0.508 | 1.661534 | Sapphire, surface 20 in the patent |
| 21 | sphere | infinity | 24.13 | air | surface 21 in the patent |
| 22 | sphere | infinity | 0.762 | 3.424290 | Silicon, surface 22 in the patent |
| 23 | sphere | infinity | 0 | air | surface 23 in the patent, back of the silicon filter |
| 24 | sphere | infinity |  |  | image |

Materials are the index at the main wavelength. The remarks name the material.

| surface | K | A4 | A5 | A6 | A7 |
|---|---|---|---|---|---|
| 2 | -1.71138 | 7.81079515E-09 | -2.20302203E-10 | 4.95956491E-12 | -3.41807972E-14 |
| 3 | 0 | 3.08940027E-07 | 1.20705446E-08 | -1.86223817E-09 | 1.12096013E-10 |
| 9 | 0 | 2.3387594E-06 | 4.02372309E-06 | -2.75040057E-08 | -9.50558312E-11 |
| 11 | 0 | 1.58283387E-05 | 1.63495103E-07 | -6.39298349E-08 | 5.08017799E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 264.432 | mm | 1.06 | printed | table, 10.4107 inch |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the radius of surface 10 is printed as 0.37587767 inch. With 0.73587767, as in the two
  other tables with this lens, the focal length is the printed 10.4107 inch; as printed it would be
  2.119.
- The table goes on 1.75 inch behind the silicon filter and the same distance back. These two rows
  are left out, so the image lies at the back of the filter.
- The patent gives inches. All lengths were multiplied by 25.4 and the aspheric terms turned into
  mm.
- The middle of the beam is blocked: a disc of 1.2 inch (30.5 mm) diameter in front of surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
