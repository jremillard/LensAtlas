# Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.8

- lens: US6765729B2/embodiment-5
- source: US6765729B2
- example: Embodiment 5, Tables 10 and 11, FIG. 3, in text.md
- type: lithography, mirrors and lenses
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.8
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

- Object at a distance of 75.023 from surface 1.
- Stop: surface 28.
- Numerical aperture at the object 0.16.
- Field: not given in the text.
- Image: surface 43, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -147.1623 | 15.984 | CaF2 |  |
| 2 | even asphere | -180.9092 | 0.7 | air |  |
| 3 | sphere | -195.2149 | 16.044 | CaF2 |  |
| 4 | sphere | 429.6174 | 25.915 | air |  |
| 5 | sphere | 1041.8189 | 32.79 | CaF2 |  |
| 6 | sphere | -323.4463 | 1.842 | air |  |
| 7 | sphere | 1391.461 | 40 | CaF2 |  |
| 8 | sphere | -434.9808 | 0.7 | air |  |
| 9 | sphere | -867.3896 | 23.643 | CaF2 |  |
| 10 | sphere | -340.2224 | 96.83 | air |  |
| 11 | sphere | infinity | -96.83 | mirror | flat mirror, drawn straight |
| 12 | sphere | -284.7532 | -39.085 | CaF2 |  |
| 13 | sphere | 2733.3227 | -0.7 | air |  |
| 14 | sphere | -251.834 | -37.88 | CaF2 |  |
| 15 | sphere | -1890.6267 | -37.107 | air |  |
| 16 | sphere | 1652.3835 | -15 | CaF2 |  |
| 17 | even asphere | -123.2342 | -34.072 | air |  |
| 18 | sphere | 7167.3148 | -26.162 | CaF2 |  |
| 19 | even asphere | -161.5294 | -16.98 | air |  |
| 20 | even asphere | -7689.1844 | -15 | CaF2 |  |
| 21 | sphere | -364.447 | -10.232 | air |  |
| 22 | sphere | infinity | -239.911 | CaF2 |  |
| 23 | sphere | infinity | -19.521 | air |  |
| 24 | sphere | 436.4421 | 19.521 | mirror | concave mirror |
| 25 | sphere | infinity | 119.955 | CaF2 |  |
| 26 | sphere | infinity | -119.955 | mirror | beam splitter surface, drawn straight |
| 27 | sphere | infinity | -2.5 | air |  |
| 28 | sphere | infinity | -7.32 | air | stop |
| 29 | even asphere | -11835.2915 | -21.153 | CaF2 |  |
| 30 | sphere | -22182.225 | -0.7 | air |  |
| 31 | sphere | -395.2489 | -20 | CaF2 |  |
| 32 | sphere | -1962.5819 | -10.468 | air |  |
| 33 | sphere | -299.9226 | -27.263 | CaF2 |  |
| 34 | sphere | -25197.9401 | -0.752 | air |  |
| 35 | sphere | -321.0548 | -22.837 | CaF2 |  |
| 36 | sphere | -144.5063 | -5.603 | air |  |
| 37 | sphere | -178.0837 | -22.597 | CaF2 |  |
| 38 | sphere | 338.4456 | -0.7 | air |  |
| 39 | sphere | -96.0589 | -23.237 | CaF2 |  |
| 40 | even asphere | -141.1939 | -0.871 | air |  |
| 41 | sphere | -94.5774 | -51.253 | CaF2 |  |
| 42 | even asphere | -970.0583 | -4.18 | air |  |
| 43 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55841. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.58E-08 | 6.7E-13 | 2.3E-17 | 1.07E-22 | -7.06E-27 | 0 | 0 | 0 |
| 17 | 0 | -2.95E-08 | -1.03E-12 | 3.89E-17 | -1.19E-21 | 2.4E-24 | -7.2E-29 | 0 | 0 |
| 19 | 0 | 1.39E-07 | 4.23E-12 | 1.09E-16 | -1.59E-20 | 0 | 0 | 0 | 0 |
| 20 | 0 | 4.78E-08 | 4.96E-12 | 3.33E-16 | 0 | 0 | 0 | 0 | 0 |
| 29 | 0 | 4.62E-08 | 5.21E-13 | 2.76E-16 | -1.12E-19 | 3.26E-23 | -5.38E-27 | 4.85E-31 | -1.79E-35 |
| 40 | 0 | 2E-07 | 7.54E-12 | -1.6E-15 | 6.1E-20 | 1.08E-23 | 0 | 0 | 0 |
| 42 | 0 | -3.82E-07 | 3.51E-10 | -9.86E-14 | -9.85E-16 | 1.57E-18 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |
| image | paraxial image behind the last surface of the table |  | -4.18 | mm | 0.05 | printed | last thickness of the table |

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
- Aperture: the numerical aperture 0.8 at the image is printed. The one at the object is this times
  the magnification.
- Check of the table: with the full aperture the light on the axis has path differences of about 2.2
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
