# Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.85

- lens: US6765729B2/embodiment-6
- source: US6765729B2
- example: Embodiment 6, Tables 12 and 13, FIG. 4, in text.md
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

- Object at a distance of 26.737 from surface 1.
- Stop: surface 30.
- Numerical aperture at the object 0.17.
- Field: not given in the text.
- Image: surface 45, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -366.9645 | 15 | CaF2 |  |
| 2 | even asphere | 415.6221 | 0.708 | air |  |
| 3 | sphere | 256.8403 | 15 | CaF2 |  |
| 4 | sphere | 600.266 | 22.819 | air |  |
| 5 | sphere | -168.4344 | 15 | CaF2 |  |
| 6 | sphere | 1523.0512 | 16.298 | air |  |
| 7 | sphere | -320.6541 | 23.151 | CaF2 |  |
| 8 | sphere | -177.2161 | 0.7 | air |  |
| 9 | sphere | 696.7469 | 28.536 | CaF2 |  |
| 10 | sphere | -556.3056 | 0.7 | air |  |
| 11 | sphere | 305.0769 | 48.354 | CaF2 |  |
| 12 | sphere | 2871.7213 | 109.377 | air |  |
| 13 | sphere | infinity | -109.377 | mirror | flat mirror, drawn straight |
| 14 | even asphere | -199.288 | -27.759 | CaF2 |  |
| 15 | sphere | -448.2896 | -0.789 | air |  |
| 16 | sphere | -144.8182 | -51.573 | CaF2 |  |
| 17 | sphere | -814.4178 | -5.106 | air |  |
| 18 | sphere | -336.8842 | -16.074 | CaF2 |  |
| 19 | sphere | -118.996 | -23.692 | air |  |
| 20 | sphere | -356.8073 | -15 | CaF2 |  |
| 21 | sphere | -114.0033 | -43.916 | air |  |
| 22 | sphere | 139.4303 | -15 | CaF2 |  |
| 23 | sphere | -603.1581 | -7.132 | air |  |
| 24 | sphere | infinity | -194.813 | CaF2 |  |
| 25 | sphere | infinity | -20.251 | air |  |
| 26 | even asphere | 382.9129 | 20.251 | mirror | concave mirror |
| 27 | sphere | infinity | 109.907 | CaF2 |  |
| 28 | sphere | infinity | -109.907 | mirror | beam splitter surface, drawn straight |
| 29 | sphere | infinity | -2.5 | air |  |
| 30 | sphere | infinity | -2.5 | air | stop |
| 31 | even asphere | -243.6014 | -15 | CaF2 |  |
| 32 | sphere | -167.8596 | -0.7 | air |  |
| 33 | sphere | -100.3661 | -31.95 | CaF2 |  |
| 34 | sphere | -593.7295 | -13.613 | air |  |
| 35 | sphere | 366.2235 | -31.682 | CaF2 |  |
| 36 | sphere | -1205.5606 | -0.7 | air |  |
| 37 | sphere | -474.0574 | -15 | CaF2 |  |
| 38 | even asphere | 287.5815 | -0.7 | air |  |
| 39 | sphere | -96.5382 | -15 | CaF2 |  |
| 40 | sphere | -218.7472 | -0.7 | air |  |
| 41 | even asphere | -77.7014 | -30.491 | CaF2 |  |
| 42 | sphere | -204.5141 | -0.7 | air |  |
| 43 | sphere | -202.1856 | -21.49 | CaF2 |  |
| 44 | even asphere | -39102.8993 | -4.022 | air |  |
| 45 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.55841. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.26E-09 | 2.06E-12 | -6.06E-17 | 9.79E-21 | -1.35E-24 | 9E-29 | 0 | 0 |
| 14 | 0 | 1.72E-08 | 3.66E-13 | 8.9E-18 | 1.17E-22 | 7.83E-27 | 0 | 0 | 0 |
| 26 | 0 | -5.67E-11 | -3.02E-14 | -6.77E-19 | -1.74E-22 | 1.78E-26 | -1.75E-30 | 8.35E-35 | -2.03E-39 |
| 31 | 0 | 1.96E-08 | 1.34E-12 | -1.76E-16 | 1.43E-19 | -5.09E-23 | 1.14E-26 | -1.39E-30 | 7.66E-35 |
| 38 | 0 | -5.6E-08 | -6.6E-12 | 1.87E-15 | -5.3E-19 | 1.03E-22 | -7.02E-27 | 0 | 0 |
| 41 | 0 | -5.82E-09 | 1.33E-11 | 4.77E-15 | 9.39E-18 | -3.77E-21 | 1.63E-24 | 0 | 0 |
| 44 | 0 | -3.2E-07 | 3.78E-10 | 6.07E-13 | -1.98E-15 | 6.11E-18 | -7.14E-21 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.2 |  | 0.0008 | printed | text |
| na_image | numerical aperture at the image | axis | 0.85 |  | 0.0085 | printed | text |
| image | paraxial image behind the last surface of the table |  | -4.022 | mm | 0.05 | printed | last thickness of the table |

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
- Check of the table: with the full aperture the light on the axis has path differences of about 5.6
  wavelengths at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
