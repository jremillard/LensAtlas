# Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.85

- lens: US6765729B2/embodiment-3
- source: US6765729B2
- example: Embodiment 3, Tables 6 and 7, FIG. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.85
- wavelength_um: 0.15763
- reading: AI

## Description

A five times reducing lens for wafer steppers and scanners, by Carl Zeiss. The first lenses send the
light through a beam splitter cube to a concave mirror. The mirror alone, without lenses beside it,
turns the spreading beam into a narrowing one. The beam splitter then sends it to the last group of
lenses, which focuses it on the wafer. No image is made on the way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157.63 nm, the wavelength of the patent: CaF2 1.55841.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 34.921 from surface 1.
- Stop: surface 30.
- Numerical aperture at the object 0.17.
- Field: not given in the text.
- Image: surface 45, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -144.147 | 20 | CaF2 |  |
| 2 | sphere | -143.5689 | 24.849 | air |  |
| 3 | sphere | -158.057 | 15 | CaF2 |  |
| 4 | sphere | 445.5917 | 26.465 | air |  |
| 5 | sphere | -362291.091 | 41.157 | CaF2 |  |
| 6 | even asphere | -167.7266 | 0.731 | air |  |
| 7 | sphere | -204.1721 | 23.093 | CaF2 |  |
| 8 | sphere | -521.4298 | 4.512 | air |  |
| 9 | sphere | 1233.1796 | 38.161 | CaF2 |  |
| 10 | sphere | -355.3331 | 0.7 | air |  |
| 11 | sphere | -785.3737 | 30 | CaF2 |  |
| 12 | sphere | -367.3718 | 107.715 | air |  |
| 13 | sphere | infinity | -107.715 | mirror | flat mirror, drawn straight |
| 14 | sphere | -285.7912 | -35.606 | CaF2 |  |
| 15 | sphere | -1724.253 | -15.9 | air |  |
| 16 | sphere | -236.6968 | -39.993 | CaF2 |  |
| 17 | sphere | -9508.9014 | -20.148 | air |  |
| 18 | sphere | -644.5295 | -15.053 | CaF2 |  |
| 19 | sphere | -178.8829 | -32.313 | air |  |
| 20 | even asphere | 1546.3666 | -14.968 | CaF2 |  |
| 21 | sphere | -127.6893 | -32.237 | air |  |
| 22 | even asphere | 495.5614 | -14.016 | CaF2 |  |
| 23 | sphere | -320.2759 | -11.993 | air |  |
| 24 | sphere | infinity | -259.835 | CaF2 |  |
| 25 | sphere | infinity | -21.856 | air |  |
| 26 | sphere | 451.0521 | 21.856 | mirror | concave mirror |
| 27 | sphere | infinity | 129.918 | CaF2 |  |
| 28 | sphere | infinity | -129.918 | mirror | beam splitter surface, drawn straight |
| 29 | sphere | infinity | -2.5 | air |  |
| 30 | sphere | infinity | -7.158 | air | stop |
| 31 | even asphere | 960.72 | -18.405 | CaF2 |  |
| 32 | sphere | -655.2188 | -1.009 | air |  |
| 33 | even asphere | -146.1225 | -33.261 | CaF2 |  |
| 34 | sphere | -1131.294 | -13.637 | air |  |
| 35 | sphere | 434.9503 | -24.693 | CaF2 |  |
| 36 | even asphere | 593.2116 | -0.7 | air |  |
| 37 | sphere | -167.6296 | -18 | CaF2 |  |
| 38 | sphere | -132.7409 | -0.7 | air |  |
| 39 | sphere | -84.2028 | -26.09 | CaF2 |  |
| 40 | even asphere | -474.4717 | -0.7 | air |  |
| 41 | sphere | -131.1971 | -18.013 | CaF2 |  |
| 42 | sphere | -190.6516 | -0.701 | air |  |
| 43 | sphere | -98.2752 | -52.926 | CaF2 |  |
| 44 | even asphere | -28685.5352 | -4.061 | air |  |
| 45 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55841. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 8.43E-09 | 1.79E-13 | 4.97E-18 | -3.05E-22 | 5.83E-26 | -2.28E-30 | -6.73E-34 | 8.91E-38 | -3.43E-42 |
| 20 | 0 | -5.28E-08 | 5.01E-12 | -3.19E-16 | 3.55E-20 | -3.52E-24 | -1.17E-29 | 7.01E-32 | -8.69E-36 | 3.43E-40 |
| 22 | 0 | 1.96E-08 | -1.76E-12 | -3.33E-17 | 2.21E-20 | -7.35E-24 | 5.06E-28 | 1.95E-31 | -4.82E-35 | 3.11E-39 |
| 31 | 0 | 3.74E-08 | -4.29E-12 | 5.69E-16 | -5.41E-20 | 2.63E-24 | 1.41E-28 | -4.22E-33 | -2.53E-36 | 1.99E-40 |
| 33 | 0 | -7.28E-08 | 2.53E-12 | -5.66E-16 | 5.21E-20 | -2.73E-24 | -1.56E-28 | 4.86E-33 | 1.62E-36 | -1.58E-40 |
| 36 | 0 | -4.71E-08 | 4.18E-12 | 4.85E-16 | -1.11E-19 | 9.25E-24 | -5.4E-28 | -1.21E-31 | 2.84E-35 | -1.6E-39 |
| 40 | 0 | -1.78E-07 | -2.45E-11 | 2.53E-16 | 3.65E-19 | -1.34E-22 | -3.39E-27 | 8.65E-30 | -2.02E-33 | 1.26E-37 |
| 44 | 0 | -2.79E-07 | 2.75E-10 | -9.23E-14 | 2.19E-16 | 2.15E-27 | 2.76E-31 | 2.74E-31 | -7.16E-27 | 1.15E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.0085 | printed | text |
| image | paraxial image behind the last surface of the table |  | -4.061 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is best at the exit of the beam splitter. The plane there is taken.
- The table prints the index 1.55841 and no name. The text says that the lenses for 157 nm are of
  calcium fluoride.
- The terms of the aspheric surfaces are printed with only three digits. That alone gives a few
  wavelengths of path difference.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.85 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis has path differences of about 6.5
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
