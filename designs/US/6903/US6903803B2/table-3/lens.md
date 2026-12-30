# Lithography lens with two diffractive surfaces for 157 nm, NA 0.75

- lens: US6903803B2/table-3
- source: US6903803B2
- example: Table 3, FIG. 9, in text.md
- type: lithography, lenses
- elements: 21
- surfaces: sphere, even asphere, diffractive
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.15763
- reading: AI

## Description

A four times reducing lens for making chips, by Nikon. All 19 lenses are of calcium fluoride
(fluorite), and two flat plates carry a diffractive pattern of fine rings. The pattern bends blue
and red light the other way than a lens does. So the color error is corrected with one material
only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.63 nm, the wavelength of the patent: CaF2 1.5593067.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 55 from surface 1.
- Stop: surface 32.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 11.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1369.992 | 16.233 | CaF2 | asphere |
| 2 | 290.313 | 21.361 | air |  |
| 3 | -171.363 | 15.555 | CaF2 |  |
| 4 | -3754.999 | 7.864 | air | asphere |
| 5 | -504.939 | 49.546 | CaF2 |  |
| 6 | -203.373 | 2.176 | air |  |
| 7 | 34133.009 | 33.313 | CaF2 |  |
| 8 | -210.834 | 1 | air |  |
| 9 | 618.914 | 25.606 | CaF2 |  |
| 10 | -660.786 | 1 | air |  |
| 11 | 149.583 | 29.844 | CaF2 |  |
| 12 | 307.782 | 1 | air |  |
| 13 | 140.106 | 29.162 | CaF2 |  |
| 14 | 172.83 | 9.848 | air | asphere |
| 15 | 421.804 | 23.405 | CaF2 |  |
| 16 | 103.521 | 31.676 | air |  |
| 17 | -260.885 | 18.193 | CaF2 |  |
| 18 | 433.853 | 80.189 | air |  |
| 19 | -99.106 | 30.213 | CaF2 |  |
| 20 | 674.459 | 28.426 | air | asphere |
| 21 | -124.63 | 38.33 | CaF2 |  |
| 22 | -143.905 | 1 | air |  |
| 23 | -612.558 | 32.321 | CaF2 |  |
| 24 | -200 | 1 | air |  |
| 25 | 1174.146 | 41.004 | CaF2 |  |
| 26 | -292.606 | 1 | air |  |
| 27 | infinity | 15 | CaF2 |  |
| 28 | infinity | 0 | 1001 | diffractive layer |
| 29 | -484309.817 | 40.728 | air | diffractive layer, back, asphere |
| 30 | -2397.653 | 20.257 | CaF2 |  |
| 31 | 360.526 | 42.7 | air | asphere |
| 32 | infinity | 48.118 | air |  |
| 33 | infinity | 13.013 | CaF2 |  |
| 34 | infinity | 0 | 1001 | diffractive layer |
| 35 | -659916.992 | 16.667 | air | diffractive layer, back, asphere |
| 36 | 729.16 | 29.578 | CaF2 |  |
| 37 | -729.16 | 3.317 | air |  |
| 38 | 462.425 | 23.973 | CaF2 |  |
| 39 | 14595.759 | 1.221 | air |  |
| 40 | 315.432 | 23.545 | CaF2 |  |
| 41 | 356.945 | 1 | air |  |
| 42 | 131.719 | 43.074 | CaF2 |  |
| 43 | 1380.673 | 18.685 | air | asphere |
| 44 | 272.686 | 45.834 | CaF2 |  |
| 45 | infinity | 13 | air |  |

CaF2 is calcium fluoride with the index 1.5593067. 1001 is the index of the thin diffractive layer
at this wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.06E-07 | -1.82E-11 | 1.11E-15 | -1.68E-19 | 3.22E-23 | -3.49E-27 | 0 | 0 | 0 |
| 4 | 0 | 9.47E-08 | -1.1E-11 | 3.06E-16 | 2.46E-20 | -2.98E-24 | 3.79E-29 | 0 | 0 | 0 |
| 14 | 0 | -5.61E-08 | 7.56E-13 | -9.84E-17 | -1.87E-21 | -2.08E-25 | -7.12E-31 | 0 | 0 | 0 |
| 20 | 0 | 5.14E-08 | -3.23E-12 | 3.76E-17 | 1.16E-20 | -9.18E-25 | 1.71E-29 | 0 | 0 | 0 |
| 29 | 0 | 1.5E-11 | 7.17E-17 | 4.16E-21 | 5.28E-27 | 0 | 0 | 0 | 0 | 0 |
| 31 | 0 | -2.1E-08 | -1.17E-13 | -5.59E-18 | 6.37E-22 | -1.93E-27 | 5.78E-31 | 0 | 0 | 0 |
| 35 | 0 | 5.16E-12 | 7.78E-17 | -1.58E-21 | -9.48E-26 | 0 | 0 | 0 | 0 | 0 |
| 43 | 0 | -1.66E-09 | 3.68E-12 | -3.49E-16 | 3.61E-20 | -3.05E-24 | 1.41E-28 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 13 | mm | 0.06 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane between the two diffractive plates is taken.
- The diffractive surface is written the way of the patent: as a layer of thickness 0 with the index
  1001.
- The text gives the index of calcium fluoride rounded, 1.559. With 1.5593067, the usual number at
  157.63 nm, the image is at the printed place.
- The terms of the aspheric surfaces have only three digits. That may explain the path difference
  that is left.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: half the printed image diameter of 23 mm. The field is a slit of 22 x 6 mm.
- Check of the table: with the full aperture the light on the axis has path differences of about 3.3
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
