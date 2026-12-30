# Lithography lens with mirrors, 157 nm, NA 0.75, table 6

- lens: US6473243B1/embodiment-6
- source: US6473243B1
- example: Table 6, in text.md
- type: lithography, mirrors and lenses
- elements: 13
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
"Catadioptric imaging system and a projection exposure apparatus provided with said imaging system".
Two mirrors with a hole in the middle fold the light on one straight axis. The light passes some
surfaces near the mirrors more than once, and the table lists each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 168.8638 from surface 1.
- Stop: surface 9.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 8.2.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 412.267 | 55 | 1.5600000 |  |
| 2 | sphere | 278.271 | 4.037 | air |  |
| 3 | even asphere | 351.636 | 55 | 1.5600000 |  |
| 4 | sphere | -196.4722 | 128.641 | air |  |
| 5 | sphere | 1852.9256 | 55 | 1.5600000 |  |
| 6 | even asphere | 737.1318 | 64.319 | air |  |
| 7 | even asphere | 115.3693 | 20 | 1.5600000 |  |
| 8 | sphere | 195.0739 | 9.315 | air |  |
| 9 | sphere | infinity | 47.118 | air | stop |
| 10 | even asphere | 176.4495 | 49.11 | 1.5600000 |  |
| 11 | sphere | 471.5455 | 87.737 | air |  |
| 12 | sphere | 962.6665 | 52.276 | 1.5600000 |  |
| 13 | even asphere | -200.4321 | 2.246 | air |  |
| 14 | sphere | -2276.0089 | 35.813 | 1.5600000 |  |
| 15 | even asphere | -117.954 | 1 | air |  |
| 16 | sphere | 95.8649 | 52.621 | 1.5600000 |  |
| 17 | even asphere | 59.426 | 21.926 | air |  |
| 18 | sphere | infinity | 249.86 | air |  |
| 19 | sphere | 4745.5417 | 35 | 1.5600000 |  |
| 20 | even asphere | 1103.5766 | 13.736 | air |  |
| 21 | sphere | -1937.5263 | -13.736 | mirror |  |
| 22 | even asphere | 1103.5766 | -35 | 1.5600000 |  |
| 23 | sphere | 4745.5417 | -209.86 | air |  |
| 24 | sphere | 353.9951 | 209.86 | mirror |  |
| 25 | sphere | 4745.5417 | 35 | 1.5600000 |  |
| 26 | even asphere | 1103.5766 | 23.736 | air |  |
| 27 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.27122E-08 | -1.25498E-12 | 1.61545E-18 | 9.57506E-22 | 0 | 0 |
| 3 | 0 | -5.65486E-08 | 5.36737E-13 | 2.99175E-17 | -1.1061E-21 | 5.74319E-26 | 0 |
| 6 | 0 | 1.01578E-07 | -3.89894E-12 | 1.30511E-16 | 3.97806E-21 | -1.68419E-24 | 0 |
| 7 | 0 | -4.36213E-08 | -9.63479E-12 | -3.88721E-16 | 2.56221E-20 | -8.85379E-24 | 0 |
| 10 | 0 | -1.13559E-07 | -3.09916E-12 | -2.68461E-16 | -4.57597E-20 | 0 | 0 |
| 13 | 0 | -1.82574E-07 | -1.23744E-11 | 2.29903E-15 | 1.45553E-19 | -1.80396E-23 | -2.73373E-27 |
| 15 | 0 | 5.37993E-07 | -3.74964E-11 | 1.14E-14 | -2.61321E-18 | 2.78112E-22 | 0 |
| 17 | 0 | -1.04755E-06 | 1.86438E-10 | -7.77809E-14 | -7.29218E-17 | 0 | 0 |
| 20 | 0 | -2.23719E-09 | -5.41768E-17 | -5.34948E-21 | 1.98586E-23 | -8.17492E-28 | 1.14608E-32 |
| 22 | 0 | -2.23719E-09 | -5.41768E-17 | -5.34948E-21 | 1.98586E-23 | -8.17492E-28 | 1.14608E-32 |
| 26 | 0 | -2.23719E-09 | -5.41768E-17 | -5.34948E-21 | 1.98586E-23 | -8.17492E-28 | 1.14608E-32 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: the term C_10 of surface 13 is printed as .45553 x 10^-19. 1.45553 x 10^-19 is used. The
  first digit is lost, in both patents. Of all digits and signs only +1 fits: the path difference on
  the axis at NA 0.75 is 0.04 of a wavelength, with any other it is 0.9 or more.
- Object distance: not printed. With 168.8638 the magnification is the printed 0.25, and the image
  then lies at the printed 23.736 behind the last surface.
- Index: some lines of the index column have slipped by one row. The index is put behind the front
  side of each lens.
- Field: the image field has a diameter of 16.4 mm.
- With this correction the path difference on the axis at NA 0.75 is 0.04 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
