# Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.85

- lens: US6765729B2/embodiment-4
- source: US6765729B2
- example: Embodiment 4, Tables 8 and 9, in text.md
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

- Object at a distance of 35.442 from surface 1.
- Stop: surface 30.
- Numerical aperture at the object 0.17.
- Field: not given in the text.
- Image: surface 45, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -136.4043 | 15 | CaF2 |  |
| 2 | sphere | -136.4127 | 30.561 | air |  |
| 3 | sphere | -148.1696 | 15.611 | CaF2 |  |
| 4 | sphere | 496.3223 | 27.462 | air |  |
| 5 | sphere | -6515.4006 | 40 | CaF2 |  |
| 6 | even asphere | -175.9965 | 0.7 | air |  |
| 7 | sphere | -217.2231 | 22.309 | CaF2 |  |
| 8 | sphere | -402.0377 | 3.157 | air |  |
| 9 | sphere | 1094.4566 | 39.559 | CaF2 |  |
| 10 | sphere | -366.1274 | 0.7 | air |  |
| 11 | sphere | -606.9599 | 21.178 | CaF2 |  |
| 12 | sphere | -344.2934 | 125 | air |  |
| 13 | sphere | infinity | -125 | mirror | flat mirror, drawn straight |
| 14 | sphere | -256.8607 | -35.242 | CaF2 |  |
| 15 | sphere | -1073.3629 | -0.7 | air |  |
| 16 | sphere | -238.0238 | -40 | CaF2 |  |
| 17 | sphere | -10795.1914 | -18.391 | air |  |
| 18 | sphere | -598.3939 | -15.331 | CaF2 |  |
| 19 | sphere | -183.3664 | -22.55 | air |  |
| 20 | even asphere | -3632.8802 | -15 | CaF2 |  |
| 21 | sphere | -124.0037 | -36.596 | air |  |
| 22 | even asphere | 334.4845 | -15 | CaF2 |  |
| 23 | sphere | -351.348 | -11.495 | air |  |
| 24 | sphere | infinity | -259.916 | CaF2 |  |
| 25 | sphere | infinity | -21.739 | air |  |
| 26 | sphere | 453.7818 | 21.739 | mirror | concave mirror |
| 27 | sphere | infinity | 129.958 | CaF2 |  |
| 28 | sphere | infinity | -129.958 | mirror | beam splitter surface, drawn straight |
| 29 | sphere | infinity | -2.5 | air |  |
| 30 | sphere | infinity | -10.611 | air | stop |
| 31 | even asphere | 441.3057 | -20 | CaF2 |  |
| 32 | sphere | -1362.4398 | -0.7 | air |  |
| 33 | even asphere | -137.4273 | -33.622 | CaF2 |  |
| 34 | sphere | -802.6309 | -10.323 | air |  |
| 35 | sphere | 1035.8108 | -24.037 | CaF2 |  |
| 36 | even asphere | 3460.0271 | -0.7 | air |  |
| 37 | sphere | -180.4152 | -20 | CaF2 |  |
| 38 | sphere | -142.5835 | -0.7 | air |  |
| 39 | sphere | -85.8684 | -24.909 | CaF2 |  |
| 40 | even asphere | -420.7458 | -0.7 | air |  |
| 41 | sphere | -121.5434 | -20 | CaF2 |  |
| 42 | sphere | -170.3607 | -0.7 | air |  |
| 43 | sphere | -88.9044 | -52.562 | CaF2 |  |
| 44 | sphere | -1435.4203 | -4.158 | air |  |
| 45 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55841. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 6.79E-09 | 1.43E-13 | 3.37E-18 | 3.89E-23 | 0 | 0 |
| 20 | 0 | -1.98E-08 | 2.45E-12 | -7.82E-17 | 5.18E-21 | -1.63E-26 | -1.04E-29 |
| 22 | 0 | -5.02E-10 | -1.02E-12 | -4.11E-17 | 5.56E-21 | -1.58E-24 | 0 |
| 31 | 0 | 2.13E-08 | -4.19E-12 | 6.56E-16 | -5.8E-20 | 2.93E-24 | 0 |
| 33 | 0 | -5.77E-08 | 3.12E-12 | -6.22E-16 | 5.56E-20 | -3.26E-24 | -3.99E-29 |
| 36 | 0 | -4.68E-08 | 3.75E-12 | 6.37E-16 | -1.42E-19 | 6.45E-24 | 0 |
| 40 | 0 | -1.84E-07 | -1.96E-11 | -5.18E-16 | 4.29E-19 | -8.45E-23 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.0085 | printed | text |
| image | paraxial image behind the last surface of the table |  | -4.158 | mm | 0.05 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: the blur grows from 19 um on the axis to 43 um at the edge of the field. No single
  misprint was found that explains it.
- Stop: the text says that it is best at the exit of the beam splitter. The plane there is taken.
- Correction: the term C1 of surface 22 is printed as -5.02E-08, and the path difference would be
  158 wavelengths. With E-10 it is 6. The number itself may also be misprinted.
- The table prints the index 1.55841 and no name. The text says that the lenses for 157 nm are of
  calcium fluoride.
- The terms of the aspheric surfaces are printed with only three digits. That alone gives a few
  wavelengths of path difference.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.85 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis has path differences of about 5.8
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
