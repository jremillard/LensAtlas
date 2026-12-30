# Lithography lens for 193 nm, NA 0.85

- lens: US6788389B2/table-3
- source: US6788389B2
- example: Tables 3 and 4, in text.md
- type: lithography, lenses
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.85
- wavelength_um: 0.1933
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 193 nm, by Nikon, from the patent
"Production method of projection optical system". Lenses of quartz and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193.3 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 58.02355731 from surface 1.
- Stop: not given in the text. Use surface 30. No expected value depends on it.
- Numerical aperture at the object 0.2125.
- Field: image heights up to 11.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16644.993 | 14.681 | 1.5603261 |  |
| 2 | 200 | 38.16 | air | asphere |
| 3 | -97.636 | 39.394 | 1.5603261 |  |
| 4 | -3498.612 | 1.963 | air |  |
| 5 | 20854.806 | 47.225 | 1.5014548 |  |
| 6 | -189.24 | 1 | air |  |
| 7 | -1848.127 | 33.691 | 1.5603261 |  |
| 8 | -335.321 | 1 | air |  |
| 9 | 1292.071 | 37.309 | 1.5603261 |  |
| 10 | -600.215 | 1.331 | air |  |
| 11 | 492.732 | 38.73 | 1.5603261 |  |
| 12 | -3044.576 | 77.326 | air |  |
| 13 | 190 | 48.156 | 1.5014548 |  |
| 14 | 833.704 | 12.324 | air |  |
| 15 | 177.093 | 34.107 | 1.5603261 |  |
| 16 | 525.225 | 8.344 | air | asphere |
| 17 | 1357.022 | 39.94 | 1.5603261 |  |
| 18 | 104.862 | 40.492 | air |  |
| 19 | -211.803 | 13 | 1.5603261 |  |
| 20 | 167.689 | 25.248 | air |  |
| 21 | -172.613 | 14.042 | 1.5603261 |  |
| 22 | 207.257 | 6.376 | air | asphere |
| 23 | 377.821 | 39.683 | 1.5014548 |  |
| 24 | -169.378 | 86.157 | air |  |
| 25 | -380.085 | 20 | 1.5603261 |  |
| 26 | 515.903 | 7.314 | air | asphere |
| 27 | 504.576 | 50.802 | 1.5014548 |  |
| 28 | -308.601 | 1 | air |  |
| 29 | 1127.574 | 30.958 | 1.5603261 |  |
| 30 | -781.573 | 19.652 | air |  |
| 31 | 763.98 | 52.719 | 1.5603261 |  |
| 32 | -331.674 | 21.193 | air |  |
| 33 | -211.49 | 25.066 | 1.5603261 |  |
| 34 | -300 | 26.763 | air |  |
| 35 | 1063.093 | 41.88 | 1.5603261 |  |
| 36 | -559.169 | 1 | air |  |
| 37 | 189.378 | 50.245 | 1.5603261 |  |
| 38 | 764.962 | 1 | air |  |
| 39 | 145.835 | 35.087 | 1.5603261 |  |
| 40 | 235.771 | 1 | air | asphere |
| 41 | 178.25 | 45.678 | 1.5014548 |  |
| 42 | 406.631 | 6.433 | air |  |
| 43 | -5014.697 | 43.998 | 1.5014548 |  |
| 44 | infinity | 10.5 | air |  |

The number in the material column is the index at 193.3 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.46009E-07 | 5.90179E-12 | -2.85131E-16 | 2.35015E-20 | -2.37508E-24 | 1.91471E-28 |
| 16 | 0 | 2.2941E-08 | -2.79417E-13 | 1.01711E-17 | 5.51466E-22 | -5.807E-26 | 4.36407E-30 |
| 22 | 0 | 7.96135E-09 | -3.69012E-12 | 1.92746E-17 | 5.3056E-21 | -2.9198E-26 | -2.77045E-29 |
| 26 | 0 | 2.10366E-08 | -6.46685E-13 | -6.55139E-18 | 2.42688E-22 | 1.18912E-27 | -3.53855E-31 |
| 40 | 0 | -1.69325E-08 | 6.62066E-13 | -9.55142E-18 | -1.36736E-21 | 1.08003E-25 | -4.11596E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. It says that the image side is telecentric. With the stop
  at surface 30 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.85. The one at the object is
  calculated with the magnification.
- Field: B = 23.4 mm is printed, the diameter of the image field.
- Object distance: not printed. With 58.0236 the magnification is the printed one.
- With NA 0.85 the path difference on the axis is 0.074 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
