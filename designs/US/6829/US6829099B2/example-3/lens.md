# Lithography lens with two mirrors and two diffractive surfaces, 157 nm, NA 0.6, example 3

- lens: US6829099B2/example-3
- source: US6829099B2
- example: Example 3, in text.md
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

- Object at a distance of 68.238 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.15.
- Field: image heights up to 16.75.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -628.549 | 18 | 1.56 |  |
| 2 | even asphere | -400 | 1.156 | air |  |
| 3 | sphere | 237.446 | 24.168 | 1.56 |  |
| 4 | even asphere | -584.866 | 220.411 | air |  |
| 5 | even asphere | -191.564 | 24.572 | 1.56 |  |
| 6 | sphere | -456.235 | 2.714 | air |  |
| 7 | even asphere | -287.559 | -2.714 | mirror | mirror |
| 8 | sphere | -456.235 | -24.572 | 1.56 |  |
| 9 | even asphere | -191.564 | -210.411 | air |  |
| 10 | even asphere | 626.588 | 298.657 | mirror | mirror |
| 11 | sphere | 264.313 | 29.512 | 1.56 |  |
| 12 | even asphere | -944.879 | 479.022 | air |  |
| 13 | sphere | infinity | 10 | 1.56 |  |
| 14 | sphere | infinity | 59.858 | air | diffractive |
| 15 | sphere | infinity | 1 | air | stop |
| 16 | sphere | infinity | 10 | 1.56 |  |
| 17 | sphere | infinity | 1 | air | diffractive |
| 18 | even asphere | 135 | 26.636 | 1.56 |  |
| 19 | sphere | 188.482 | 48.819 | air |  |
| 20 | even asphere | 120 | 32.5 | 1.56 |  |
| 21 | sphere | -410.282 | 19.31 | air |  |
| 22 | even asphere | 102.069 | 29.133 | 1.56 |  |
| 23 | sphere | infinity | 28 | air |  |
| 24 | sphere | infinity |  |  | image |

The number in the material column is the index at 157 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.493793E-08 | -5.59871E-12 | -1.038264E-16 | 2.163582E-20 | -2.502558E-24 | 1.655468E-28 | 0 |
| 4 | 0 | -1.074488E-08 | 7.677562E-12 | -6.075624E-16 | 4.435628E-20 | -2.689531E-24 | 3.201159E-29 | 0 |
| 5 | 0 | -1.771367E-08 | -4.429027E-12 | 3.722296E-15 | -1.456801E-18 | 9.767799E-22 | -1.159244E-25 | 0 |
| 7 | 0 | 7.72894E-09 | 1.15524E-12 | 1.644424E-15 | -5.308747E-19 | 3.526786E-22 | -4.164371E-26 | 0 |
| 9 | 0 | -1.771367E-08 | -4.429027E-12 | 3.722296E-15 | -1.456801E-18 | 9.767799E-22 | -1.159244E-25 | 0 |
| 10 | 0 | -4.157583E-09 | 8.141977E-14 | 1.615963E-18 | 3.2144E-22 | -2.958951E-26 | 5.128353E-31 | 0 |
| 12 | 0 | 1.356704E-08 | -1.897035E-13 | 1.115481E-17 | -3.25626E-21 | 1.535275E-25 | -2.389171E-30 | 0 |
| 18 | 0 | 3.711673E-08 | 9.195962E-13 | 1.864848E-16 | -4.130019E-20 | 7.981582E-24 | -6.489593E-28 | 0 |
| 20 | 0 | -2.29373E-07 | -1.175638E-11 | -4.60303E-16 | 1.824753E-19 | -4.973576E-23 | 5.909887E-27 | 0 |
| 22 | 0 | 1.686911E-07 | 4.302865E-11 | 6.552415E-15 | -2.329619E-18 | 1.59541E-21 | -4.013024E-25 | 0 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 14 | -1.017755E-03 | 5.058745E-08 | -8.433401E-15 | 1.032705E-18 | -3.172816E-23 |
| 17 | -5.148019E-04 | -2.786775E-08 | 2.624114E-12 | -5.484800E-17 | 4.631525E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.6. The one at the object is
  calculated with the magnification.
- Field: a ring between the image heights 11.25 and 16.75.
- Sign of the diffractive terms: only with the sign turned round does the table give the
  magnification 0.2500 and a round image distance.
- Last thickness: not printed. It is the image distance that follows from the table.
- With NA 0.6 the path difference on the axis, diffractive surfaces included, is 0.12 of a
  wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
