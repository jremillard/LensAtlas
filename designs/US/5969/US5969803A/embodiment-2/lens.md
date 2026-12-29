# Lithography lens for 248 nm, NA 0.6

- lens: US5969803A/embodiment-2
- source: US5969803A
- example: Second embodiment, Table 2, in text.md
- type: lithography, lenses
- elements: 31
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Four groups of lenses, all of
fused silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 93.000141 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 22.730656 | 1.508379 |  |
| 2 | -348.22215 | 0.927615 | air |  |
| 3 | 398.79364 | 20.579296 | 1.508379 |  |
| 4 | -581.53986 | 0.619113 | air |  |
| 5 | 272.40981 | 23.572987 | 1.508379 |  |
| 6 | -438.22424 | 2.029472 | air |  |
| 7 | -335.26916 | 12.5 | 1.508379 |  |
| 8 | -899.84281 | 0.539164 | air |  |
| 9 | 268.78253 | 19.433439 | 1.508379 |  |
| 10 | -724.85365 | 0.5 | air |  |
| 11 | infinity | 12.5 | 1.508379 |  |
| 12 | 85.12202 | 18.65665 | air |  |
| 13 | -664.96082 | 11 | 1.508379 |  |
| 14 | 123.69106 | 19.866522 | air |  |
| 15 | -136.08667 | 12.5 | 1.508379 |  |
| 16 | infinity | 24.26938 | air |  |
| 17 | -194.98556 | 12.5 | 1.508379 |  |
| 18 | infinity | 5.661843 | air |  |
| 19 | -475.4161 | 19.92382 | 1.508379 |  |
| 20 | -190.30869 | 1.48448 | air |  |
| 21 | 1288.578 | 28.947007 | 1.508379 |  |
| 22 | -234.25074 | 0.52028 | air |  |
| 23 | 633.57789 | 31.713881 | 1.508379 |  |
| 24 | -280.90539 | 0.5 | air |  |
| 25 | 743.17377 | 18.515699 | 1.508379 |  |
| 26 | -1319.53706 | 0.5 | air |  |
| 27 | 326.05469 | 21.838808 | 1.508379 |  |
| 28 | infinity | 0.5 | air |  |
| 29 | 182.52177 | 30.0905 | 1.508379 |  |
| 30 | -1644.04641 | 0.5 | air |  |
| 31 | infinity | 12.5 | 1.508379 |  |
| 32 | 279.99433 | 8.565043 | air |  |
| 33 | infinity | 12.5 | 1.508379 |  |
| 34 | 125.72991 | 25.17899 | air |  |
| 35 | -175.79443 | 12.5 | 1.508379 |  |
| 36 | 191.70845 | 28.866473 | air |  |
| 37 | -126.73258 | 12.5 | 1.508379 |  |
| 38 | infinity | 17.361655 | air |  |
| 39 | -301.59039 | 20.648121 | 1.508379 |  |
| 40 | -175.00354 | 19.357628 | air |  |
| 41 | infinity | 16.452562 | air | stop |
| 42 | -3151.52899 | 26.151894 | 1.508379 |  |
| 43 | -281.96664 | 0.5 | air |  |
| 44 | 1703.96335 | 37 | 1.508379 |  |
| 45 | -268.6719 | 0.5 | air |  |
| 46 | 369.87688 | 18 | 1.508379 |  |
| 47 | 223.6658 | 10.037497 | air |  |
| 48 | 334.59631 | 37.859082 | 1.508379 |  |
| 49 | -486.17073 | 0.5 | air |  |
| 50 | 147.19273 | 42.495143 | 1.508379 |  |
| 51 | 559.7146 | 0.5 | air |  |
| 52 | 126.02818 | 25.94952 | 1.508379 |  |
| 53 | 186.46087 | 0.5 | air |  |
| 54 | 126.28361 | 18.000337 | 1.508379 |  |
| 55 | 143.95233 | 18.67888 | air |  |
| 56 | 423.71558 | 12.51808 | 1.508379 |  |
| 57 | 66.16686 | 12.505721 | air |  |
| 58 | 132.0733 | 23.776208 | 1.508379 |  |
| 59 | -764.01444 | 5.056036 | air |  |
| 60 | infinity | 10 | 1.508379 |  |
| 61 | 75.38687 | 0.5 | air |  |
| 62 | 53.64362 | 27.120375 | 1.508379 |  |
| 63 | infinity | 16.999929 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 16.999929 | mm | 0.068 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives the diameter of the field on the wafer, 26.4 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.02 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
