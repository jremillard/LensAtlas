# US6903343B2: Folded telescope for a laser spot at 1064 nm, 276 mm, F/4.2

- lens: US6903343B2/laser-spot
- source: US6903343B2
- example: Tables 10 to 17, in text.md
- type: infrared telescope
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: index
- configurations: 1
- object: infinity
- focal_length_mm: 275.887
- f_number: 4.2
- half_field_deg: 0.5
- wavelength_um: 1.064
- reading: AI

## Description

Shows the spot of a laser designator on the detector of the heat camera. It uses the front mirrors
and the relay lenses of the camera, but the light passes the arsenic trisulfide secondary and is
reflected at its back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 1.064 um, the main wavelength of the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 0.5 degrees.
- Image: surface 32, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 76.2 | air | surface 1 in the patent |
| 2 | even asphere | -236.797214 | 7.62 | 1.428534 | CaF2, surface 2 in the patent |
| 3 | sphere | -287.618212 | -7.62 | mirror | surface 3 in the patent |
| 4 | even asphere | -236.797214 | -68.58 | air | surface 4 in the patent |
| 5 | even asphere | -414.972972 | -3.302 | 2.469290 | As2S3, surface 5 in the patent, stop |
| 6 | sphere | -222.055885 | -3.302 | air | surface 6 in the patent |
| 7 | sphere | 99.0238535 | -3.302 | 2.469290 | As2S3, surface 7 in the patent |
| 8 | even asphere | 140.259497 | 3.302 | mirror | surface 8 in the patent |
| 9 | sphere | 99.0238535 | 3.302 | air | surface 9 in the patent |
| 10 | sphere | -222.055885 | 3.302 | 2.469290 | As2S3, surface 10 in the patent |
| 11 | even asphere | -414.972972 | 43.18 | air | surface 11 in the patent |
| 12 | sphere | 88.9 | 2.54 | 1.428534 | CaF2, surface 12 in the patent |
| 13 | sphere | 315.464863 | 11.8803445 | air | surface 13 in the patent |
| 14 | sphere | 640.53263 | 2.54 | 2.482134 | ZnSe, surface 14 in the patent |
| 15 | sphere | 63.1424701 | 11.43 | air | surface 15 in the patent |
| 16 | sphere | -14.9414164 | 3.81 | 2.482134 | ZnSe, surface 16 in the patent |
| 17 | even asphere | -13.0228127 | 30.48 | air | surface 17 in the patent |
| 18 | sphere | 18.6912928 | 5.08 | 2.482134 | ZnSe, surface 18 in the patent |
| 19 | even asphere | 70.9276938 | 0.254 | air | surface 19 in the patent |
| 20 | sphere | 10.6783998 | 2.54 | 1.428534 | CaF2, surface 20 in the patent |
| 21 | sphere | 6.858 | 6.35 | air | surface 21 in the patent |
| 22 | sphere | infinity | 0.508 | 2.593302 | AMTIR-1, surface 22 in the patent |
| 23 | sphere | infinity | 3.556 | 2.593302 | AMTIR-1, surface 23 in the patent |
| 24 | sphere | infinity | 0.508 | air | surface 24 in the patent |
| 25 | sphere | infinity | 0.508 | 1.754553 | Sapphire, surface 25 in the patent |
| 26 | sphere | infinity | 0.889 | air | surface 26 in the patent |
| 27 | sphere | infinity | 0 | air | surface 27 in the patent |
| 28 | sphere | infinity | 0.508 | 1.754553 | Sapphire, surface 28 in the patent |
| 29 | sphere | infinity | 24.13 | air | surface 29 in the patent |
| 30 | sphere | infinity | 0.762 | 3.486409 | Silicon, surface 30 in the patent |
| 31 | sphere | infinity | 0 | air | surface 31 in the patent, back of the silicon filter |
| 32 | sphere | infinity |  |  | image |

Materials are the index at the main wavelength. The remarks name the material.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.71138 | 7.81079515E-09 | -8.67331508E-12 | 7.68734099E-15 | -2.08584022E-18 |
| 4 | -1.71138 | 7.81079515E-09 | -8.67331508E-12 | 7.68734099E-15 | -2.08584022E-18 |
| 5 | 0 | 3.08940027E-07 | 4.75218291E-10 | -2.88647494E-12 | 6.84051841E-15 |
| 8 | 0 | 3.16632681E-07 | -2.39413866E-10 | 3.12855758E-13 | 1.24260245E-15 |
| 11 | 0 | 3.08940027E-07 | 4.75218291E-10 | -2.88647494E-12 | 6.84051841E-15 |
| 17 | 0 | 2.3387594E-06 | 1.58414295E-07 | -4.26312941E-11 | -5.80066272E-15 |
| 19 | 0 | 1.58283387E-05 | 6.43681508E-09 | -9.90914423E-11 | 3.10011482E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 275.887 | mm | 1.1 | printed | table, 10.8617 inch |

## Printed but not compared

- The column GIH of the table, 0.0922 inch (2.34 mm). It seems to be the height of the image; the
  patent does not explain it.
- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table goes on 1.75 inch behind the silicon filter and the same distance back. These two rows
  are left out, so the image lies at the back of the filter.
- The printed length, 8.1027 inch, is 0.09 more than the table gives. Focal length and focus fit the
  table.
- The patent gives inches. All lengths were multiplied by 25.4 and the aspheric terms turned into
  mm.
- The middle of the beam is blocked: a disc of 1.2 inch (30.5 mm) diameter in front of surface 1.
- The patent calls the aspheric terms a_4, a_5, a_6 and a_7, and its formula is missing in the text.
  They belong to the powers 4, 6, 8 and 10: so the light meets on the axis within 0.02 mm at the
  edge of the opening. With the powers 4, 5, 6 and 7 it would be 0.25 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
