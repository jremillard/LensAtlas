# Lithography lens with mirrors, 193 nm, NA 0.7, table 2

- lens: US6665126B2/embodiment-2
- source: US6665126B2
- example: Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 32
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.19331
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Zeiss, from the patent
"Projection exposure lens with aspheric elements". Flat mirrors fold the light to a concave mirror
and back.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 35 from surface 1.
- Stop: surface 57.
- Numerical aperture at the object 0.175.
- Field: image heights up to 17.8.
- Image: surface 68, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 443.12451 | 16 | 1.560289 |  |
| 2 | sphere | -18962.23411 | 82 | air |  |
| 3 | sphere | infinity | 408.713716 | air |  |
| 4 | sphere | infinity | 0 | air |  |
| 5 | sphere | 513.10831 | 35 | 1.560289 |  |
| 6 | sphere | -789.1984 | 7.958704 | air |  |
| 7 | sphere | -431.08447 | 15 | 1.560289 |  |
| 8 | sphere | 2470.39244 | 39.539157 | air |  |
| 9 | sphere | -305.22015 | 15 | 1.560289 |  |
| 10 | sphere | -2422.57208 | 38.046226 | air |  |
| 11 | sphere | -202.24219 | 15 | 1.560289 |  |
| 12 | sphere | -372.89974 | 12.390873 | air |  |
| 13 | sphere | infinity | 1e-05 | mirror | plane mirror |
| 14 | sphere | 277.5861 | 12.390873 | mirror | mirror |
| 15 | sphere | 372.89974 | 15 | 1.560289 |  |
| 16 | sphere | 202.24219 | 38.046226 | air |  |
| 17 | sphere | 2422.57208 | 15 | 1.560289 |  |
| 18 | sphere | 305.22015 | 39.539157 | air |  |
| 19 | sphere | -2470.39244 | 15 | 1.560289 |  |
| 20 | sphere | 431.08447 | 7.958704 | air |  |
| 21 | sphere | 789.1984 | 35 | 1.560289 |  |
| 22 | sphere | -513.10831 | 444.481741 | air |  |
| 23 | sphere | infinity | 0 | air |  |
| 24 | sphere | infinity | 63.77886 | air |  |
| 25 | sphere | 390.52726 | 31.324696 | 1.560289 |  |
| 26 | sphere | -683.31437 | 6.752019 | air |  |
| 27 | sphere | 1069.12804 | 24.466364 | 1.560289 |  |
| 28 | sphere | -1717.09522 | 19.648878 | air |  |
| 29 | sphere | -271.40065 | 24.662421 | 1.560289 |  |
| 30 | sphere | 585.28487 | 4.258045 | air |  |
| 31 | sphere | 1037.54513 | 47.522078 | 1.560289 |  |
| 32 | sphere | -299.20504 | 1 | air |  |
| 33 | sphere | 1517.35976 | 14.493847 | 1.560289 |  |
| 34 | sphere | -1667.38733 | 29.793625 | air |  |
| 35 | sphere | 374.98529 | 38.496191 | 1.560289 |  |
| 36 | sphere | 215.15028 | 58.056542 | air |  |
| 37 | sphere | -244.39173 | 20.364718 | 1.560289 |  |
| 38 | sphere | -481.59968 | 1 | air |  |
| 39 | sphere | 685.96658 | 50 | 1.560289 |  |
| 40 | sphere | -466.91597 | 124.805511 | air |  |
| 41 | sphere | 337.88037 | 26.730825 | 1.560289 |  |
| 42 | sphere | 60685.02516 | 1 | air |  |
| 43 | sphere | 307.00084 | 25.717686 | 1.560289 |  |
| 44 | sphere | 173.62675 | 54.50137 | air |  |
| 45 | sphere | -283.94563 | 28.052025 | 1.560289 |  |
| 46 | sphere | -1327.6013 | 127.853517 | air |  |
| 47 | sphere | -457.68711 | 32.289214 | 1.560289 |  |
| 48 | sphere | -280.72637 | 1 | air |  |
| 49 | sphere | 350.95083 | 33.551443 | 1.560289 |  |
| 50 | sphere | 233.87449 | 11 | air |  |
| 51 | sphere | 316.35603 | 44.382117 | 1.560289 |  |
| 52 | sphere | -1117.4255 | 1 | air |  |
| 53 | sphere | 218.72076 | 22.816384 | 1.560289 |  |
| 54 | sphere | 170.60059 | 13.06678 | air |  |
| 55 | sphere | 248.49595 | 27.215517 | 1.560289 |  |
| 56 | sphere | 2867.70932 | -0.636677 | air |  |
| 57 | sphere | infinity | 5.190673 | air | stop |
| 58 | sphere | 159.10817 | 37.337945 | 1.560289 |  |
| 59 | even asphere | 450.28461 | 13.813926 | air |  |
| 60 | sphere | 4993.99819 | 56.358019 | 1.560289 |  |
| 61 | sphere | 125.35419 | 8.227596 | air |  |
| 62 | sphere | 178.76516 | 35.546249 | 1.560289 |  |
| 63 | sphere | -544.56516 | 0.1 | air |  |
| 64 | sphere | 111.13737 | 65 | 1.501436 |  |
| 65 | sphere | 633.24492 | 0.1 | air |  |
| 66 | sphere | 218.73155 | 30.206802 | 1.501436 |  |
| 67 | sphere | -335.35055 | 12.082469 | air |  |
| 68 | sphere | infinity |  |  | image |

The number in the material column is the index at 193.3 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 59 | 0 | 2.84543E-10 | -1.21419E-13 | -2.94548E-18 | -1.12803E-22 | 1.07208E-27 | 6.06134E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.7. The one at the object is
  calculated with the magnification.
- Index: not printed. 1.560289 for quartz glass and 1.501436 for calcium fluoride at 193.3 nm are
  used.
- Field: a slit of 30 x 7 mm, 6 mm off the axis at the image.
- Straight drawing: the folding mirrors stand at an angle in the patent. The table has them straight
  on one axis.
- With NA 0.7 the path difference on the axis is 0.046 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
