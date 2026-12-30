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

| material | 4.3 um | 3.6 um | 5.1 um |
|---|---|---|---|
| 1.406725 | 1.406725 | 1.413222 | 1.397784 |
| 2.432024 | 2.432024 | 2.434727 | 2.429151 |
| 2.512965 | 2.512965 | 2.515686 | 2.510511 |
| 1.661534 | 1.661534 | 1.691581 | 1.617929 |
| 3.424290 | 3.424290 | 3.427537 | 3.421964 |

Refractive index at each wavelength, printed in the patent.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.71138 | 7.81079515E-09 | -8.67331508E-12 | 7.68734099E-15 | -2.08584022E-18 |
| 3 | 0 | 3.08940027E-07 | 4.75218291E-10 | -2.88647494E-12 | 6.84051841E-15 |
| 9 | 0 | 2.3387594E-06 | 1.58414295E-07 | -4.26312941E-11 | -5.80066272E-15 |
| 11 | 0 | 1.58283387E-05 | 6.43681508E-09 | -9.90914423E-11 | 3.10011482E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 264.432 | mm | 1.06 | printed | table, 10.4107 inch |

## Printed but not compared

- The column GIH of the table, 0.4529 inch (11.5 mm). It seems to be the height of the image; the
  patent does not explain it.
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
- The patent calls the aspheric terms a_4, a_5, a_6 and a_7, and its formula is missing in the text.
  They belong to the powers 4, 6, 8 and 10: so the light of the full opening meets on the axis
  within 0.004 mm. With the powers 4, 5, 6 and 7 it would be 0.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
