# Lithography lens with four mirrors on one axis for 157 nm, NA 0.75

- lens: US6636350B2/table-1
- source: US6636350B2
- example: Table 1, in text.md
- type: lithography, mirrors and lenses
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.15763
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. The first group has four
mirrors and a few lenses next to the second mirror. The second group has only lenses and focuses the
light on the wafer. All parts stand on one axis, no flat mirror and no beam splitter is needed, and
the middle of the beam stays free. The field is a slit beside the axis. All lenses are of calcium
fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.63 nm, the wavelength of the patent: CaF2 1.55841.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 34 from surface 1.
- Stop: surface 37.
- Numerical aperture at the object 0.1875.
- Field: object heights up to 75.
- Image: surface 46, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 147.23281 | 21 | CaF2 |  |
| 2 | even asphere | 236.79522 | 1 | air |  |
| 3 | sphere | 145.44401 | 27 | CaF2 |  |
| 4 | sphere | 224.64885 | 51.185724 | air |  |
| 5 | sphere | -223.00016 | 25.004072 | CaF2 |  |
| 6 | sphere | -184.59445 | 162.666291 | air |  |
| 7 | sphere | -97.2363 | 12 | CaF2 |  |
| 8 | sphere | -928.69926 | 24.980383 | air |  |
| 9 | sphere | -75.28503 | 15 | CaF2 |  |
| 10 | sphere | -116.14787 | 3 | air |  |
| 11 | even asphere | -134.28262 | -3 | mirror | concave mirror |
| 12 | sphere | -116.14787 | -15 | CaF2 |  |
| 13 | sphere | -75.28503 | -24.980383 | air |  |
| 14 | sphere | -928.69926 | -12 | CaF2 |  |
| 15 | sphere | -97.2363 | -162.666291 | air |  |
| 16 | sphere | -184.59445 | -25.004072 | CaF2 |  |
| 17 | sphere | -223.00016 | -11.195502 | air |  |
| 18 | even asphere | -363.91714 | 11.195502 | mirror | concave mirror |
| 19 | sphere | -223.00016 | 25.004072 | CaF2 |  |
| 20 | sphere | -184.59445 | 162.666291 | air |  |
| 21 | sphere | infinity | 15 | air | helper surface in air |
| 22 | sphere | infinity | 24.980383 | air |  |
| 23 | sphere | infinity | 67.808099 | air | helper surface in air |
| 24 | sphere | infinity | 266.861281 | air | helper surface in air |
| 25 | sphere | -470.62323 | -266.861281 | mirror | concave mirror |
| 26 | even asphere | -210.8457 | 266.861281 | mirror | concave mirror |
| 27 | sphere | infinity | 35.031723 | air |  |
| 28 | even asphere | 1621.8 | 33 | CaF2 |  |
| 29 | sphere | -747.60113 | 67.85932 | air |  |
| 30 | sphere | 827.21786 | 27 | CaF2 |  |
| 31 | sphere | -1939.5 | 20.227637 | air |  |
| 32 | sphere | 197.25357 | 14.999969 | CaF2 |  |
| 33 | sphere | 128.31113 | 39.542169 | air |  |
| 34 | even asphere | -1370.1 | 24 | CaF2 |  |
| 35 | sphere | -253.41246 | 18.476467 | air |  |
| 36 | sphere | 109.90063 | 30.001392 | CaF2 |  |
| 37 | sphere | 242.2374 | 22.529315 | air | stop |
| 38 | sphere | -264.99438 | 46.219742 | CaF2 |  |
| 39 | sphere | -372.29467 | 0.998929 | air |  |
| 40 | even asphere | 173.30822 | 24 | CaF2 |  |
| 41 | sphere | 1411.6 | 4.8459 | air |  |
| 42 | sphere | 110.28842 | 22.740804 | CaF2 |  |
| 43 | sphere | 160.79657 | 13.371732 | air |  |
| 44 | sphere | 69.10873 | 45.1856 | CaF2 |  |
| 45 | even asphere | -895.78799 | 11.999039 | air |  |
| 46 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55841. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.733E-08 | 2.0113E-12 | -8.7126E-17 | 1.181E-20 |
| 11 | 0 | 4.7481E-09 | 5.0657E-13 | -2.8459E-18 | 9.3483E-22 |
| 18 | 0 | -1.0796E-08 | 1.7083E-14 | -3.2818E-17 | 1.4363E-21 |
| 26 | 0 | -4.1994E-09 | -9.0403E-14 | -2.974E-18 | -1.0634E-22 |
| 28 | 0 | 1.5558E-08 | -8.5409E-13 | 1.2324E-17 | -5.597E-22 |
| 34 | 0 | -1.6477E-08 | 1.5551E-12 | -5.4207E-17 | 5.5674E-21 |
| 40 | 0 | 6.2852E-08 | -9.1553E-12 | -6.2804E-16 | -9.4662E-20 |
| 45 | 0 | -1.1359E-07 | 2.8152E-10 | -1.7188E-13 | 5.0774E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 11.999039 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the thickness of surface 25 is printed as -255.861281. With -266.861281 the whole
  length is 1152.5365, exactly as printed, and magnification and image are right.
- The exponent of the term C of surface 28 is cut off, "0.123240E-1". E-16 fits best and is taken.
- Second patent: US6873476B2 prints the same listing with fewer reading errors. It confirms the two
  corrections above and gives the radius of surface 25 as 470.62323 (here 470.52323). This is used;
  the path difference falls from 3.6 to 1.4 wavelengths.
- Look again: 1.4 wavelengths are left. If the term A of surface 26 were -.719940E-08 in place of
  -.419940E-08, they would fall to 0.08. Both patents print the 4, so it is kept.
- The surfaces 21, 23 and 24 are curved in the listing but have air on both sides. They only help
  the drawing and are plane here.
- The aspheric terms A, B, C, D of the listing are A4, A6, A8, A10.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: the greatest height in the listing (YOB).
- Check of the table: with the full aperture the light on the axis has path differences of about 1.4
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
