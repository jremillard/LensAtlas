# Lithography system of six mirrors, 13.5 nm, NA 0.2

- lens: US6975385B2/table-3
- source: US6975385B2
- example: Table 3, in text.md
- type: lithography, mirrors
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.2
- wavelength_um: 0.0135
- reading: AI

## Description

A reduction system of six aspheric mirrors for wafer scanners with extreme ultraviolet light of 13.5
nm, by Canon, from the patent "Projection optical system and exposure apparatus". Only a narrow ring
around the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 537.842 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.05.
- Field: object heights 118 to 122.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1465.55 | -243.584 | mirror | mirror |
| 2 | even asphere | 1500 | 1050.92 | mirror | mirror, stop |
| 3 | even asphere | -602.189 | -234.849 | mirror | mirror |
| 4 | even asphere | -1166.99 | 237.404 | mirror | mirror |
| 5 | even asphere | 235.677 | -401.363 | mirror | mirror |
| 6 | even asphere | 466.992 | 445.363 | mirror | mirror |
| 7 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -87.9603 | 1.53133E-09 | -3.48543E-13 | 3.42921E-17 | -1.99972E-21 | -3.64266E-26 | 1.44221E-29 | -6.66808E-34 |
| 2 | -0.1142 | 4.11163E-09 | 1.61416E-13 | 2.72128E-17 | -2.16871E-20 | 1.19733E-23 | -1.89512E-27 | -2.1182E-31 |
| 3 | -0.3071 | 4.09715E-10 | 7.98901E-16 | -2.64411E-20 | -8.34208E-25 | 2.26571E-30 | 3.58302E-34 | -3.17613E-39 |
| 4 | -0.706 | 1.82346E-09 | 1.87885E-13 | 1.87469E-17 | -2.10147E-21 | -6.71237E-26 | 1.29276E-29 | -3.67142E-34 |
| 5 | 0.6103 | -6.4462E-09 | 1.4911E-11 | -3.18041E-15 | 2.07279E-19 | 6.48371E-22 | -3.46942E-25 | 5.94278E-29 |
| 6 | 0.0031 | 4.54351E-12 | -1.23324E-16 | 1.49354E-20 | -2.03237E-24 | 1.37369E-28 | -4.76734E-33 | 6.57963E-38 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object heights 118 to 122 | 0.25 |  | 0.002 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.2. The one at the object is
  calculated with the magnification.
- Field: a narrow arc between the object heights 118 and 122, about 30 at the image.
- Stop: the text puts it on the second mirror.
- Real rays from the object height 120 through the stop meet within 0.5 micrometer at the printed
  image plane, and the magnification there is 0.2500, so the table is right. Close to the axis it is
  0.2513.
- The table was read by an AI from the text of the patent and traced before it was taken.
