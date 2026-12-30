# Lithography lens for 193 nm, NA 0.65, example 7

- lens: US6621555B1/example-7
- source: US6621555B1
- example: Numerical example 7, in text.md
- type: lithography, lenses
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.65
- wavelength_um: 0.193
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 193 nm, by Canon, from
the patent "Projection optical system and projection exposure apparatus with the same, and device
manufacturing method". 13 lenses, many of them aspheric, so that fewer lenses are needed than usual.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 193 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 70 from surface 1.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Numerical aperture at the object 0.1625.
- Field: image heights up to 13.65.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.834 | 40 | 1.56020 | asphere |
| 2 | -2204.367 | 48.301 | air | asphere |
| 3 | 117.104 | 40 | 1.56020 |  |
| 4 | 136.645 | 23.945 | air |  |
| 5 | -141.268 | 10 | 1.56020 | asphere |
| 6 | 153.903 | 29.127 | air | asphere |
| 7 | -86.471 | 22.693 | 1.56020 |  |
| 8 | -2380.713 | 74.228 | air |  |
| 9 | 13169.64 | 54.046 | 1.56020 |  |
| 10 | -197.958 | 3 | air |  |
| 11 | 1153.12 | 50.098 | 1.56020 | asphere |
| 12 | -272.743 | 3 | air | asphere |
| 13 | 164.261 | 55.052 | 1.56020 |  |
| 14 | 695.66 | 65.937 | air |  |
| 15 | -792.673 | 18.178 | 1.56020 | asphere |
| 16 | 163.351 | 43.522 | air | asphere |
| 17 | -154.77 | 10 | 1.56020 |  |
| 18 | 465.852 | 70.283 | air |  |
| 19 | 1313.769 | 39.444 | 1.56020 |  |
| 20 | -230.952 | 3.401 | air |  |
| 21 | 230.618 | 41.629 | 1.56020 | asphere |
| 22 | -1095.767 | 4.457 | air | asphere |
| 23 | 162.697 | 36.856 | 1.56020 |  |
| 24 | 521.931 | 56.084 | air |  |
| 25 | 126.48 | 36.438 | 1.56020 | asphere |
| 26 | 394.895 | 50.281 | air | asphere |

The number in the material column is the index at 193 nm.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3466662 | 1.433507E-07 | -2.133046E-12 | 5.836183E-17 | 0 | 0 | 0 | 0 |
| 2 | 2 | 7.959536E-08 | -3.744211E-12 | -1.133348E-16 | 0 | 0 | 0 | 0 |
| 5 | 1.004511 | -1.573887E-07 | -6.45696E-12 | 8.518749E-16 | 0 | 0 | 0 | 0 |
| 6 | -0.6754456 | -1.134021E-07 | 2.106544E-11 | -3.105587E-16 | 0 | 0 | 0 | 0 |
| 11 | 1.323098 | -1.22729E-08 | 1.434144E-13 | -4.525546E-18 | 0 | 0 | 0 | 0 |
| 12 | 0.1664589 | -1.227018E-09 | 1.626884E-13 | -1.920513E-18 | 0 | 0 | 0 | 0 |
| 15 | -2 | -5.08576E-08 | 4.13914E-12 | -8.157887E-17 | 0 | 0 | 0 | 0 |
| 16 | 0.9336532 | -2.144321E-08 | -9.87878E-14 | -1.742585E-17 | 0 | 0 | 0 | 0 |
| 21 | -0.3149396 | -2.740179E-09 | -2.12486E-13 | 5.859505E-18 | 0 | 0 | 0 | 0 |
| 22 | -0.4067584 | 9.667551E-09 | 2.056572E-14 | 4.774158E-18 | 0 | 0 | 0 | 0 |
| 25 | -0.2121815 | -5.135833E-08 | -3.003067E-12 | -5.838412E-18 | 0 | 0 | 0 | 0 |
| 26 | 0.1283433 | -8.510284E-08 | 6.42923E-12 | -1.84762E-16 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with K = -0.2128815 in place of -0.2121815 for surface 25 the blur at the edge of the
  field would be 0.05 um, but other single changes come close, so the printed number is kept.
- Stop: the text does not say where it is. It says that both sides are telecentric. With the stop at
  surface 18 the middle rays reach the image nearly straight, so that is the best guess.
- Aperture: the patent gives the numerical aperture at the image, 0.65. The one at the object is
  calculated with the magnification.
- Misprint: the patent prints 1316.964 for the radius of surface 9. With 13169.64 the printed
  magnification and total length follow. It is used.
- Image distance: not printed. It follows from the printed total length of 1000 mm.
- Field: 27.3 mm is the diameter on the wafer. The height is half of it.
- With this correction the path difference on the axis at NA 0.65 is 0.34 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
