# Lithography lens with two mirrors, 157 nm, NA 0.75

- lens: US6665049B1/table-3
- source: US6665049B1
- example: Table 3, in text.md
- type: lithography, mirrors and lenses
- elements: 14
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Nikon, from the patent
"Photomask, method for manufacturing the same, projection aligner using the photomask, and
projection exposing method". Two mirrors with a hole in the middle fold the light on one straight
axis. The light passes some surfaces near the mirrors more than once, and the table lists each pass.
The first plate covers the mask.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.5001 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 8.2.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5 | 1.5593 |  |
| 2 | sphere | infinity | 60.7949 | air |  |
| 3 | even asphere | -281.1116 | 45 | 1.5593 |  |
| 4 | sphere | -299.5002 | 63.9789 | air |  |
| 5 | sphere | -1017.4868 | 40 | 1.5593 |  |
| 6 | even asphere | -150 | 153.5525 | air |  |
| 7 | even asphere | 275.1888 | 35 | 1.5593 |  |
| 8 | sphere | 635.6006 | 28.2119 | air |  |
| 9 | even asphere | 331.5373 | 29.9668 | 1.5593 |  |
| 10 | sphere | 732.4869 | 49.5117 | air |  |
| 11 | sphere | infinity | 41.7982 | air | stop |
| 12 | sphere | -561.5812 | 20 | 1.5593 |  |
| 13 | even asphere | -135.2503 | 91.7743 | air |  |
| 14 | even asphere | -136.122 | 32.1863 | 1.5593 |  |
| 15 | sphere | -137.1607 | 14.4013 | air |  |
| 16 | even asphere | 1971.3346 | 39.9997 | 1.5593 |  |
| 17 | sphere | -231.1087 | 53.7569 | air |  |
| 18 | even asphere | 198.205 | 30 | 1.5593 |  |
| 19 | sphere | -122.9848 | 69.9165 | air |  |
| 20 | sphere | -117.1135 | 20 | 1.5593 |  |
| 21 | sphere | 137.7481 | 10 | air |  |
| 22 | sphere | 366.9033 | 223.1538 | air |  |
| 23 | sphere | -2851.2448 | 45 | 1.5593 |  |
| 24 | sphere | -3642.8842 | -45 | mirror | mirror |
| 25 | sphere | -2851.2448 | -223.1538 | air |  |
| 26 | sphere | 366.9033 | 223.1538 | mirror | mirror |
| 27 | sphere | -2851.2448 | 45 | 1.5593 |  |
| 28 | sphere | -3642.8842 | 10.0172 | air |  |
| 29 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -7.15887E-08 | -8.48641E-12 | -9.73476E-16 | 3.78058E-19 | -3.1283E-22 | 9.8447E-26 | -1.26344E-29 |
| 6 | 0 | -1.35485E-08 | -1.4342E-13 | 6.02671E-17 | -3.53546E-22 | -1.03079E-24 | 1.82784E-28 | -1.08066E-32 |
| 7 | 0 | -9.5E-08 | -1.55999E-11 | -9.69543E-16 | -6.43188E-20 | -8.86774E-24 | 1.20208E-27 | -8.46122E-32 |
| 9 | 0 | -8.08174E-08 | 1.99825E-11 | 1.75597E-15 | -1.7783E-20 | -1.15003E-23 | -2.69584E-27 | 3.13958E-31 |
| 13 | 0 | 1.66877E-07 | 1.28916E-11 | 1.93761E-15 | -1.17318E-19 | -1.5067E-22 | -3.70935E-26 | 9.78834E-30 |
| 14 | 0 | 3.49959E-07 | 2.05934E-11 | 3.48613E-15 | 1.27207E-20 | -1.14309E-23 | 1.8236E-27 | -3.50697E-31 |
| 16 | 0 | -2.43196E-07 | -2.52149E-11 | -3.61577E-14 | -3.80628E-19 | -1.87774E-21 | 3.81208E-26 | -1.36952E-29 |
| 18 | 0 | -1.55943E-07 | -7.2185E-13 | 1.28734E-16 | 8.98585E-20 | -2.31981E-22 | 1.7021E-25 | -4.28404E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Do not use this lens away from the axis. The five changes below repair only the image on the axis:
  at the edge of the field the blur is still 1.3 millimeters, and the magnification there is 9
  percent too large. So at least one of them is wrong or more numbers are misprinted, most likely in
  the terms of the surfaces 13, 14 and 16. No set of changes was found that makes the whole field
  sharp.
- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: A (A4) of the aspheric surface 6 (surface 14) is printed with the power 10^-8. 10^-7 is
  used.
- Misprint: C (A8) of the aspheric surface 7 (surface 16) is printed with the power 10^-15. 10^-14
  is used.
- Misprint: E (A12) of the aspheric surface 7 (surface 16) is printed with the power 10^-22. 10^-21
  is used.
- Misprint: B (A6) of the aspheric surface 1 (surface 3) is printed with the power 10^-10. 10^-12 is
  used.
- Misprint: C (A8) of the aspheric surface 1 (surface 3) is printed with the power 10^-12. 10^-16 is
  used.
- Only with these powers do the rays from the middle of the object meet in one point.
- Index of the fluorite: not printed. 1.5593 is the usual value at 157.6 nm.
- With these changes the path difference on the axis at NA 0.75 is 0.73 of a wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
