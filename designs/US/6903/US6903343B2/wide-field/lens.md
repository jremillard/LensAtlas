# US6903343B2: Folded infrared telescope, wide field, 115 mm, F/4

- lens: US6903343B2/wide-field
- source: US6903343B2
- example: Tables 18 to 25, in text.md
- type: infrared telescope
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: index
- configurations: 1
- object: infinity
- focal_length_mm: 115.311
- f_number: 4.01
- half_field_deg: 5.6
- wavelength_um: 4.3, 3.6, 5.1
- reading: AI

## Description

The wide field of the heat camera of a laser designator: a lens telescope beside the mirror
telescope. Two flat mirrors fold it into the common relay lenses. Here the folds are straightened
out: the light runs back and forth along one axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 4.3 um, the main wavelength of the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.6 degrees.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -32.7896987 | 3.81 | 1.406725 | CaF2, surface 2 in the patent |
| 2 | even asphere | -38.912403 | 20.32 | air | surface 3 in the patent |
| 3 | sphere | 158.869103 | 5.08 | 2.409960 | As2S3, surface 4 in the patent |
| 4 | sphere | -372.432782 | 12.746482 | air | surface 5 in the patent |
| 5 | sphere | 282.563422 | 5.08 | 1.406725 | CaF2, surface 6 in the patent |
| 6 | sphere | 330.20338 | 24.765 | air | surface 7 in the patent |
| 7 | sphere | infinity | -33.655 | mirror | surface 8 in the patent |
| 8 | sphere | -13.253593 | -4.572 | 3.424290 | Silicon, surface 10 in the patent |
| 9 | sphere | -9.64988697 | -11.43 | air | surface 11 in the patent |
| 10 | sphere | 26.5270678 | -5.08 | 2.432024 | ZnSe, surface 12 in the patent |
| 11 | even asphere | 17.6195307 | -16.383 | air | surface 13 in the patent |
| 12 | sphere | infinity | 11.557 | mirror | surface 14 in the patent |
| 13 | sphere | 18.6912928 | 5.08 | 2.432024 | ZnSe, surface 16 in the patent |
| 14 | even asphere | 70.9276938 | 0.254 | air | surface 17 in the patent |
| 15 | sphere | 10.6805578 | 2.54 | 1.406725 | CaF2, surface 18 in the patent |
| 16 | sphere | 6.858 | 6.35 | air | surface 19 in the patent |
| 17 | sphere | infinity | 0.508 | 2.512965 | AMTIR-1, surface 20 in the patent |
| 18 | sphere | infinity | 3.556 | 2.512965 | AMTIR-1, surface 21 in the patent |
| 19 | sphere | infinity | 0.508 | air | surface 22 in the patent |
| 20 | sphere | infinity | 0.508 | 1.661534 | Sapphire, surface 23 in the patent |
| 21 | sphere | infinity | 0.889 | air | surface 24 in the patent |
| 22 | sphere | infinity | 0 | air | surface 25 in the patent, stop |
| 23 | sphere | infinity | 0.508 | 1.661534 | Sapphire, surface 26 in the patent |
| 24 | sphere | infinity | 24.13 | air | surface 27 in the patent |
| 25 | sphere | infinity | 0.762 | 3.424290 | Silicon, surface 28 in the patent |
| 26 | sphere | infinity | 0 | air | surface 29 in the patent, back of the silicon filter |
| 27 | sphere | infinity |  |  | image |

Materials are the index at the main wavelength. The remarks name the material.

| material | 4.3 um | 3.6 um | 5.1 um |
|---|---|---|---|
| 1.406725 | 1.406725 | 1.413222 | 1.397784 |
| 2.409960 | 2.409960 | 2.412932 | 2.406851 |
| 2.432024 | 2.432024 | 2.434727 | 2.429151 |
| 2.512965 | 2.512965 | 2.515686 | 2.510511 |
| 1.661534 | 1.661534 | 1.691581 | 1.617929 |
| 3.424290 | 3.424290 | 3.427537 | 3.421964 |

Refractive index at each wavelength, printed in the patent.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.77226817E-07 | -1.7428883E-09 | 4.24389417E-12 | -5.27054288E-15 |
| 11 | 0 | -3.59703239E-06 | -3.8294679E-08 | -8.03908801E-12 | -1.71066818E-15 |
| 14 | 0 | 1.58283387E-05 | 6.43681508E-09 | -9.90914423E-11 | 3.10011482E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 115.311 | mm | 0.461 | printed | table, 4.5398 inch |

## Printed but not compared

- The column GIH of the table, 0.4471 inch (11.36 mm). It seems to be the height of the image; the
  patent does not explain it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 of the table is only a reference plane and is left out.
- The table goes on 1.75 inch behind the silicon filter and the same distance back. These two rows
  are left out, so the image lies at the back of the filter.
- The flat mirrors are tilted in the patent (45 degrees; 35, 20 and 55 degrees in the range finder).
  Here they stand straight in the axis, which changes nothing for the lens itself but would block
  the light in a real build.
- The patent gives inches. All lengths were multiplied by 25.4 and the aspheric terms turned into
  mm.
- The patent calls the aspheric terms a_4, a_5, a_6 and a_7, and its formula is missing in the text.
  They belong to the powers 4, 6, 8 and 10: so the light of the full opening meets on the axis
  within 0.002 mm. With the powers 4, 5, 6 and 7 it would be 0.07 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
