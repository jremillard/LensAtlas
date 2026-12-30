# Lithography system of five mirrors, 13.4 nm, NA 0.15

- lens: US6666560B2/table-1
- source: US6666560B2
- example: Table 1, in text.md
- type: lithography, mirrors
- elements: 5
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.15
- wavelength_um: 0.0134
- reading: AI

## Description

A reduction system of five aspheric mirrors for wafer scanners with extreme ultraviolet light of
13.4 nm, by Canon, from the patent "Reflection type demagnification optical system, exposure
apparatus, and device fabricating method". Only a narrow ring around the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Only mirrors, so no index is needed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 902.154193 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.03.
- Field: object heights up to 800.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -5915.34525 | -800 | mirror |  |
| 2 | even asphere | -996.75482 | 1616.391833 | mirror |  |
| 3 | even asphere | -2431.7408 | -2000 | mirror |  |
| 4 | even asphere | -1764.65336 | 503.406661 | mirror | stop |
| 5 | even asphere | -1010.36328 | -552.846727 | mirror |  |
| 6 | sphere | infinity |  |  | image |

All surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 13.698174 | -9.80142E-13 | 5.05963E-18 | 0 | 0 | 0 |
| 2 | -0.598169 | -9.39052E-11 | -2.73338E-17 | 0 | 0 | 0 |
| 3 | 0.018346 | -9.63953E-15 | 4.92903E-21 | 0 | 0 | 0 |
| 4 | 8.742637 | 4.15121E-12 | 9.61766E-18 | 0 | 0 | 0 |
| 5 | 0.587487 | 1.46782E-11 | 9.59098E-18 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.2 |  | 0.0008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.15. The one at the object is
  calculated with the magnification.
- Field: a narrow arc between the object heights 780 and 800, 156 to 160 at the image.
- Stop: the text says that the fourth mirror lies at the aperture stop.
- Real rays from the object height 800 meet within 0.03 micrometer at the printed image plane, so
  the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
