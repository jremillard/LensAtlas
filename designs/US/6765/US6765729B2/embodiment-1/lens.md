# Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.85

- lens: US6765729B2/embodiment-1
- source: US6765729B2
- example: Embodiment 1, Tables 1 and 2, FIG. 1, in text.md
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

- Object at a distance of 23.873 from surface 1.
- Stop: surface 30.
- Numerical aperture at the object 0.17.
- Field: not given in the text.
- Image: surface 45, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -514.1255 | 15.011 | CaF2 |  |
| 2 | sphere | 874.9597 | 19.658 | air |  |
| 3 | sphere | -164.7782 | 17.592 | CaF2 |  |
| 4 | sphere | 591.5312 | 16.698 | air |  |
| 5 | even asphere | -411.5495 | 39.945 | CaF2 |  |
| 6 | sphere | -253.8743 | 0.805 | air |  |
| 7 | sphere | 44050.2337 | 28.964 | CaF2 |  |
| 8 | sphere | -488.2655 | 0.819 | air |  |
| 9 | sphere | 6892.6647 | 30.767 | CaF2 |  |
| 10 | sphere | -416.1366 | 1.7 | air |  |
| 11 | sphere | -2639.6629 | 36.25 | CaF2 |  |
| 12 | sphere | -314 | 125.023 | air |  |
| 13 | sphere | infinity | -125.023 | mirror | flat mirror, drawn straight |
| 14 | sphere | 656.3795 | -20.364 | CaF2 |  |
| 15 | sphere | 387.2599 | -5.088 | air |  |
| 16 | even asphere | -221.0043 | -38.961 | CaF2 |  |
| 17 | sphere | -594.7813 | -104.385 | air |  |
| 18 | sphere | 2025.3852 | -15.114 | CaF2 |  |
| 19 | even asphere | -130.7295 | -32.824 | air |  |
| 20 | sphere | 450.0559 | -15.487 | CaF2 |  |
| 21 | sphere | -237.9966 | -2.286 | air |  |
| 22 | even asphere | -233.843 | -15.026 | CaF2 |  |
| 23 | sphere | -387.8199 | -11.6 | air |  |
| 24 | sphere | infinity | -260.009 | CaF2 |  |
| 25 | sphere | infinity | -21.118 | air |  |
| 26 | even asphere | 465.2956 | 21.118 | mirror | concave mirror |
| 27 | sphere | infinity | 130 | CaF2 |  |
| 28 | sphere | infinity | -130 | mirror | beam splitter surface, drawn straight |
| 29 | sphere | infinity | -2.5 | air |  |
| 30 | sphere | infinity | -2.955 | air | stop |
| 31 | even asphere | -1477.4814 | -20.003 | CaF2 |  |
| 32 | sphere | 515.0828 | -4.354 | air |  |
| 33 | sphere | 403.7271 | -20 | CaF2 |  |
| 34 | sphere | 863.568 | -0.7 | air |  |
| 35 | sphere | -115.1616 | -26.976 | CaF2 |  |
| 36 | sphere | -99.4329 | -20.828 | air |  |
| 37 | sphere | -208.5305 | -27.07 | CaF2 |  |
| 38 | sphere | 288.8063 | -0.7 | air |  |
| 39 | sphere | -111.6732 | -20 | CaF2 |  |
| 40 | even asphere | -290.3444 | -0.7 | air |  |
| 41 | sphere | -115.7493 | -42.235 | CaF2 |  |
| 42 | sphere | 1800.1763 | -0.7 | air |  |
| 43 | sphere | -1543.2041 | -20 | CaF2 |  |
| 44 | even asphere | -1520.1184 | -4.126 | air |  |
| 45 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55841. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -1.91E-09 | -1.44E-13 | -2E-18 | -1.6E-22 | 0 | 0 | 0 |
| 16 | 0 | 3.41E-09 | -4.59E-14 | -1.75E-18 | -2.93E-23 | 0 | 0 | 0 |
| 19 | 0 | 7.84E-08 | -6.81E-14 | -5.41E-17 | -5.23E-21 | 1.14E-25 | 0 | 0 |
| 22 | 0 | 2.18E-08 | -6.21E-13 | -3.93E-17 | -5.46E-21 | 3.07E-25 | 0 | 0 |
| 26 | 0 | -2.75E-10 | -7.95E-15 | -1.39E-19 | -3.14E-24 | -7.02E-29 | 0 | 0 |
| 31 | 0 | 4.74E-08 | 1.46E-12 | 7.89E-19 | 2.73E-20 | -7.42E-24 | 1.41E-27 | -1.4E-31 |
| 40 | 0 | 8.08E-08 | -1.64E-12 | 2.18E-16 | -3.23E-21 | 9.02E-24 | 0 | 0 |
| 44 | 0 | -1.84E-07 | 2.16E-10 | -2.04E-13 | 8.2E-17 | 1.26E-23 | -1.07E-34 | 0 |

| surface | A18 |
|---|---|
| 5 | 0 |
| 16 | 0 |
| 19 | 0 |
| 22 | 0 |
| 26 | 0 |
| 31 | 6.38E-36 |
| 40 | 0 |
| 44 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.0085 | printed | text |
| image | paraxial image behind the last surface of the table |  | -4.126 | mm | 0.05 | printed | last thickness of the table |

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
- Check of the table: with the full aperture the light on the axis has path differences of about 1.2
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Misprint corrected: the term C2 of surface 44 is printed as -2.16E-10. With a plus sign the blur
  at the edge of the field falls from 43 to 2 um. The rest comes from the terms with three digits.
