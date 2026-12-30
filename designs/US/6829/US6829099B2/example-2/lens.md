# Lithography lens with two mirrors and two diffractive surfaces, 157 nm, NA 0.6, example 2

- lens: US6829099B2/example-2
- source: US6829099B2
- example: Example 2, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, even asphere, diffractive, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.157
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Canon, from the patent
"Projection optical system and projection exposure apparatus". Two concave mirrors and two
diffractive surfaces remove the color error. Only a narrow ring around the axis is used.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surfaces: they add the optical path C2 r² + C4 r⁴ + ... + C10 r¹⁰ in mm at the design
  wavelength, 157 nm. The patent writes the phase (2π/λ)(C1 r² + C2 r⁴ + ...); its terms have the
  other sign here.

## System

- Object at a distance of 70.138 from surface 1.
- Stop: surface 11.
- Numerical aperture at the object 0.15.
- Field: image heights up to 16.25.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -555.578 | 22.012 | 1.56 |  |
| 2 | even asphere | -292.149 | 1 | air |  |
| 3 | sphere | 2558.756 | 25.576 | 1.56 |  |
| 4 | even asphere | -166.437 | 188.149 | air |  |
| 5 | even asphere | -336.169 | -178.149 | mirror | mirror |
| 6 | even asphere | 448.899 | 195.456 | mirror | mirror |
| 7 | sphere | 401.946 | 23.253 | 1.56 |  |
| 8 | even asphere | -403.602 | 499.775 | air |  |
| 9 | sphere | infinity | 10 | 1.56 | diffractive |
| 10 | sphere | infinity | 33.776 | air |  |
| 11 | sphere | infinity | 35.259 | air | stop |
| 12 | sphere | infinity | 10 | 1.56 |  |
| 13 | sphere | infinity | 18.767 | air | diffractive |
| 14 | even asphere | 1159.629 | 19.656 | 1.56 |  |
| 15 | sphere | -345.388 | 1 | air |  |
| 16 | sphere | 131.936 | 28.435 | 1.56 |  |
| 17 | sphere | 224.124 | 6.449 | air |  |
| 18 | sphere | 358.999 | 31.867 | 1.56 |  |
| 19 | sphere | 115.724 | 7.58 | air |  |
| 20 | even asphere | 187.254 | 37 | 1.56 |  |
| 21 | sphere | -320.754 | 1 | air |  |
| 22 | even asphere | 97.472 | 37 | 1.56 |  |
| 23 | sphere | 267.502 | 35 | air |  |
| 24 | sphere | infinity |  |  | image |

The number in the material column is the index at 157 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.988994E-08 | -6.382928E-12 | -4.437456E-16 | 3.239065E-20 | -1.083678E-23 | 9.879943E-28 | 0 |
| 4 | 0 | 1.072435E-08 | 5.530139E-12 | 2.204553E-18 | -2.736735E-20 | 1.018055E-23 | -8.825224E-28 | 0 |
| 5 | 0 | 7.884656E-08 | -5.301436E-12 | 2.342867E-15 | -8.90403E-19 | 3.479851E-22 | -6.062478E-26 | 0 |
| 6 | 0 | -7.343414E-09 | 1.256438E-13 | 2.039327E-18 | 1.593793E-22 | -1.314002E-25 | 1.039782E-29 | 0 |
| 8 | 0 | 6.447098E-09 | -5.702305E-14 | 2.811889E-18 | 9.786429E-22 | -9.983269E-26 | 1.305787E-30 | 0 |
| 14 | 0 | 9.954353E-09 | -1.222878E-12 | 7.019205E-17 | -9.086299E-21 | 4.952859E-25 | -2.706623E-29 | 0 |
| 20 | 0 | 4.070401E-08 | 2.42026E-11 | -2.619025E-15 | 2.625291E-19 | -1.93054E-23 | 5.435958E-28 | 0 |
| 22 | 0 | -2.992858E-08 | -3.2434E-11 | -1.827633E-15 | -4.670577E-19 | -7.279457E-23 | 7.047478E-27 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 9 | -7.258941E-04 | 2.816325E-08 | 5.114866E-14 | 0 | 0 |
| 13 | -5.954071E-04 | 7.587706E-09 | 9.857974E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Misprint: C (A8) of the aspheric surface 5 is printed as 2.342867e-016. 2.342867e-015 is used. The
  path difference falls from 11 to 0.04 of a wavelength.
- Field: a ring between the image heights 11.25 and 16.25.
- Sign of the diffractive terms: only with the sign turned round does the table give the
  magnification 0.2500 and a round image distance.
- Last thickness: not printed. It is the image distance that follows from the table.
- With NA 0.6 the path difference on the axis, diffractive surfaces included, is 0.04 of a
  wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
