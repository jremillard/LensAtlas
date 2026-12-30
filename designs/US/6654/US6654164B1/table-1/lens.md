# Lithography lens with two concave mirrors and a small flat mirror for 193 nm, NA 0.67

- lens: US6654164B1/table-1
- source: US6654164B1
- example: Tables I and IA, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: fused silica, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.67
- wavelength_um: 0.193
- reading: AI

## Description

A five times reducing lens for wafer steppers and scanners. Three lenses in front, then a large
concave mirror, a small flat mirror in the middle of the beam that turns the light, a second large
concave mirror, and eight lenses in front of the wafer. The small mirror covers only a few percent
of the beam. The two large mirrors stand at an angle to each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193 nm, the wavelength of the patent: SiO2 1.55.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30.875 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.134.
- Field: image heights up to 7.07.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 368.2845 | 18.525 | SiO2 |  |
| 2 | sphere | -1242.249 | 14.82 | air |  |
| 3 | sphere | 105.3077 | 18.525 | SiO2 |  |
| 4 | sphere | 95.271 | 24 | air |  |
| 5 | sphere | -193.5764 | 18.525 | SiO2 |  |
| 6 | sphere | -297.8511 | 819.5419 | air |  |
| 7 | sphere | infinity | 147.58 | air | stop |
| 8 | even asphere | -497.8865 | -322.6028 | mirror | concave mirror |
| 9 | sphere | infinity | 323.1437 | mirror | small flat mirror at 38 degrees, drawn straight |
| 10 | even asphere | -478.3385 | -323.1437 | mirror | concave mirror |
| 11 | sphere | infinity | -137.0957 | air | helper plane |
| 12 | sphere | -286.1025 | -17.29 | SiO2 |  |
| 13 | sphere | -5762.304 | -1.1115 | air |  |
| 14 | sphere | -148.028 | -13.2727 | SiO2 |  |
| 15 | sphere | -193.7651 | -1.231 | air |  |
| 16 | sphere | -138.6282 | -32.6773 | SiO2 |  |
| 17 | sphere | -211.4544 | -19.76 | air |  |
| 18 | sphere | 428.6247 | -23.9077 | SiO2 |  |
| 19 | even asphere | 603.1213 | -7.41 | air |  |
| 20 | sphere | 146.6552 | -11.115 | SiO2 |  |
| 21 | sphere | 156.9977 | -2.7341 | air |  |
| 22 | sphere | -287.1838 | -22.3328 | SiO2 |  |
| 23 | sphere | 471.6131 | -0.6175 | air |  |
| 24 | sphere | -101.1013 | -21.7 | SiO2 |  |
| 25 | sphere | -141.732 | -0.6175 | air |  |
| 26 | sphere | -132.0143 | -21.7 | SiO2 |  |
| 27 | sphere | infinity | -4 | air | helper plane |
| 28 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.55. A mirror sends the light back into the material in front
of it.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -0.3970695 | -2.6020123E-10 | -5.0990706E-16 | 1.6336221E-20 | -3.0639961E-25 | 7.5079931E-30 |
| 10 | -0.3447434 | 2.6702455E-12 | -2.3265643E-16 | -1.4316566E-20 | 3.8030308E-25 | -5.0351442E-30 |
| 19 | 0 | -1.4138791E-10 | 3.3135025E-13 | -1.9295018E-16 | 5.8356675E-20 | -6.0006468E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.67 |  | 0.0067 | printed | text |
| image | paraxial image behind the last surface of the table |  | -4 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the image is not as sharp as it must be: the blur grows from 5 micrometers to 8 at the
  edge of the field. A number must have a misprint; it could not be found from the text. Most likely
  it is the term R6 of surface 23 (surface 19 here), printed as 3.3135025 E-13: with about 7.9e-14
  the blur would be 0.2 micrometer.
- Correction: the term R4 of the first mirror is printed as -2.6020123 E-12. Only E-10 works: 1.6
  instead of 260 wavelengths.
- The table gives a "nominal" index of 1.550000, and the image is at the printed place with it. A
  path difference of 1.6 wavelengths is left on the axis. With 1.5505 it would be 0.6, but the image
  would move by 0.04 mm.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.67 at the image is printed. The one at the object is this times
  the magnification.
- Field: half the diagonal of the square field of 10 mm.
- Check of the table: with the full aperture the light on the axis has path differences of about 1.6
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
