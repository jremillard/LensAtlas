# Lithography lens with two diffractive surfaces for 157 nm, NA 0.75

- lens: US6903803B2/table-1
- source: US6903803B2
- example: Table 1, FIG. 7, in text.md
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
| 1 | 3898.447 | 13.306 | CaF2 | asphere |
| 2 | 486.711 | 16.403 | air |  |
| 3 | -168.587 | 23.207 | CaF2 |  |
| 4 | 2227.726 | 10.443 | air | asphere |
| 5 | -327.045 | 49.709 | CaF2 |  |
| 6 | -215.624 | 1 | air |  |
| 7 | 1696.173 | 28.03 | CaF2 |  |
| 8 | -325.178 | 1 | air |  |
| 9 | 521.134 | 32.82 | CaF2 |  |
| 10 | -419.204 | 1 | air |  |
| 11 | 171.992 | 25.652 | CaF2 |  |
| 12 | 330.412 | 4.28 | air |  |
| 13 | 139.024 | 32.1 | CaF2 |  |
| 14 | 128.269 | 10.277 | air | asphere |
| 15 | 183.435 | 36.732 | CaF2 |  |
| 16 | 102.175 | 30.874 | air |  |
| 17 | -260.834 | 13.139 | CaF2 |  |
| 18 | 420.621 | 67.092 | air |  |
| 19 | -97.58 | 16.089 | CaF2 |  |
| 20 | 463.064 | 26.354 | air | asphere |
| 21 | -136.183 | 39.289 | CaF2 |  |
| 22 | -154.619 | 1 | air |  |
| 23 | -305.514 | 34.294 | CaF2 |  |
| 24 | -143.368 | 4.468 | air |  |
| 25 | 229.134 | 37.386 | CaF2 |  |
| 26 | 2869.502 | 3.441 | air |  |
| 27 | infinity | 15 | CaF2 |  |
| 28 | infinity | 0 | 1001 | diffractive layer |
| 29 | -509824.084 | 25.911 | air | diffractive layer, back, asphere |
| 30 | -312.844 | 20.257 | CaF2 |  |
| 31 | -174441.248 | 20 | air |  |
| 32 | infinity | 32.069 | air |  |
| 33 | infinity | 15 | CaF2 |  |
| 34 | infinity | 0 | 1001 | diffractive layer |
| 35 | -702884.42 | 34.402 | air | diffractive layer, back, asphere |
| 36 | 692.885 | 30.706 | CaF2 |  |
| 37 | -744.752 | 2.453 | air |  |
| 38 | 418.127 | 27.577 | CaF2 |  |
| 39 | 40398.612 | 1.538 | air |  |
| 40 | 155.116 | 40.97 | CaF2 |  |
| 41 | 167.602 | 4.018 | air |  |
| 42 | 108.981 | 38.699 | CaF2 |  |
| 43 | 789.046 | 14.481 | air | asphere |
| 44 | 361.204 | 35.201 | CaF2 |  |
| 45 | 1755.193 | 13.196 | air |  |

CaF2 is calcium fluoride with the index 1.5593067. 1001 is the index of the thin diffractive layer
at this wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.73E-07 | -1E-11 | 5.58E-16 | -3.95E-20 | 4.33E-24 | -4.53E-28 | 0 | 0 | 0 |
| 4 | 0 | 4.81E-08 | -5.87E-12 | 3.7E-16 | -8.48E-21 | -7.82E-25 | 5.5E-29 | 0 | 0 | 0 |
| 14 | 0 | 1.93E-09 | 1.52E-12 | 2.66E-17 | 7.27E-21 | -3.25E-25 | 8.37E-29 | 0 | 0 | 0 |
| 20 | 0 | 8.72E-09 | -2.33E-12 | 1.21E-16 | -9.29E-21 | 4.71E-25 | -1.11E-29 | 0 | 0 | 0 |
| 29 | 0 | 1.23E-11 | -4.91E-17 | -3.34E-21 | -8.76E-26 | 0 | 0 | 0 | 0 | 0 |
| 35 | 0 | 4.49E-12 | 3.42E-16 | -6.35E-23 | 8E-26 | 0 | 0 | 0 | 0 | 0 |
| 43 | 0 | 3.93E-09 | 3.59E-12 | -1.5E-16 | -1.99E-20 | 5.54E-24 | -4.22E-28 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.75 |  | 0.0075 | printed | text |
| image | paraxial image behind the last surface of the table |  | 13.196 | mm | 0.06 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane between the two diffractive plates is taken.
- The diffractive surface is written the way of the patent: as a layer of thickness 0 with the index
  1001.
- The text gives the index of calcium fluoride rounded, 1.559. With 1.5593067, the usual number at
  157.63 nm, the image is at the printed place.
- Look again: the term A of the first diffractive surface decides the path difference. A change of
  less than one percent, from 1.23E-11 to 1.238E-11, would remove it. So it is probably rounded or
  misprinted.
- Aperture: the numerical aperture 0.75 at the image is printed. The one at the object is this times
  the magnification.
- Field: half the printed image diameter of 23 mm. The field is a slit of 22 x 6 mm.
- Check of the table: with the full aperture the light on the axis has path differences of about 13
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
