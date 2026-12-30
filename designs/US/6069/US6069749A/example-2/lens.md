# Lithography lens with a beam splitter and a concave mirror for 193 nm, NA 0.7

- lens: US6069749A/example-2
- source: US6069749A
- example: Working example 2, Table 2, in text.md
- type: lithography, mirrors and lenses
- elements: 25
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.7
- wavelength_um: 0.1933
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light goes through a few
lenses, is turned by a flat mirror, and a beam splitter sends it to a concave mirror. On its way
back it passes the beam splitter and a last group of lenses. Lenses of fused silica and calcium
fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.3 nm, the wavelength of the patent: SiO2 1.56033 and CaF2 1.50146.

## System

- Object at a distance of 54.081 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.175.
- Field: image heights up to 13.12.
- Image: surface 58, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 398.3485 | 28.311 | SiO2 |  |
| 2 | sphere | -152.8815 | 2.063 | air |  |
| 3 | sphere | -173.203 | 20 | SiO2 |  |
| 4 | sphere | -326.9423 | 11.213 | air |  |
| 5 | sphere | -170.2973 | 20 | SiO2 |  |
| 6 | sphere | 362.9306 | 25.513 | air |  |
| 7 | sphere | -138.0061 | 20 | SiO2 |  |
| 8 | sphere | 1892.01 | 27.294 | air |  |
| 9 | sphere | -161.4599 | 20 | SiO2 |  |
| 10 | sphere | -198.3378 | 1.184 | air |  |
| 11 | sphere | -828.9687 | 28.894 | SiO2 |  |
| 12 | sphere | -249.2427 | 0.5 | air |  |
| 13 | sphere | -23177.5408 | 35.081 | SiO2 |  |
| 14 | sphere | -317.2272 | 0.5 | air |  |
| 15 | sphere | 1512.1115 | 33.664 | SiO2 |  |
| 16 | sphere | -483.6264 | 130 | air |  |
| 17 | sphere | infinity | -120 | mirror | flat mirror, drawn straight |
| 18 | sphere | 796.8761 | -20 | SiO2 |  |
| 19 | sphere | 450.3279 | -70 | air |  |
| 20 | sphere | infinity | -95 | SiO2 |  |
| 21 | sphere | infinity | 95 | mirror | flat mirror (beam splitter), drawn straight |
| 22 | sphere | infinity | 7.148 | air |  |
| 23 | sphere | -959.9139 | 20 | SiO2 |  |
| 24 | sphere | 449.7724 | 23.26 | air |  |
| 25 | sphere | -657.1603 | -23.26 | mirror | concave mirror |
| 26 | sphere | 449.7724 | -20 | SiO2 |  |
| 27 | sphere | -959.9139 | -7.148 | air |  |
| 28 | sphere | infinity | -95 | SiO2 |  |
| 29 | sphere | infinity | -95 | SiO2 |  |
| 30 | sphere | infinity | -12.646 | air |  |
| 31 | sphere | -554.2348 | -20 | SiO2 |  |
| 32 | sphere | -210.2061 | -10.431 | air |  |
| 33 | sphere | -309.6006 | -42.056 | CaF2 |  |
| 34 | sphere | 273.3497 | -8.063 | air |  |
| 35 | sphere | 205.2258 | -48.157 | SiO2 |  |
| 36 | sphere | 2137.1537 | -0.5 | air |  |
| 37 | sphere | -530.138 | -28.399 | SiO2 |  |
| 38 | sphere | 3747.0381 | -10 | air |  |
| 39 | sphere | infinity | -10 | air |  |
| 40 | sphere | -1094.8819 | -34.8 | CaF2 |  |
| 41 | sphere | 261.4998 | -7.426 | air |  |
| 42 | sphere | 210.046 | -25 | SiO2 |  |
| 43 | sphere | -960.1124 | -0.5 | air |  |
| 44 | sphere | -641.9375 | -35.113 | CaF2 |  |
| 45 | sphere | 372.0247 | -0.5 | air |  |
| 46 | sphere | 6632.0219 | -25 | SiO2 |  |
| 47 | sphere | -428.2145 | -0.5 | air |  |
| 48 | sphere | -427.645 | -41.337 | CaF2 |  |
| 49 | sphere | 348.6989 | -0.5 | air |  |
| 50 | sphere | -297.7933 | -29.818 | CaF2 |  |
| 51 | sphere | 2122.4873 | -0.5 | air |  |
| 52 | sphere | -133.2424 | -45.8 | CaF2 |  |
| 53 | sphere | -638.3334 | -8.952 | air |  |
| 54 | sphere | 1231.5328 | -50 | SiO2 |  |
| 55 | sphere | 1848.6592 | -0.5 | air |  |
| 56 | sphere | -320.7237 | -50 | SiO2 |  |
| 57 | sphere | -705.3151 | -15.167 | air |  |
| 58 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56033; CaF2 is calcium fluoride with the index 1.50146. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.7 |  | 0.007 | printed | text |
| image | paraxial image behind the last surface of the table |  | -15.167 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the numerical aperture 0.7 at the image is printed. The one at the object is this times
  the magnification.
- Field: half the diagonal of the slit on the wafer, 25 mm x 8 mm, with its middle on the axis.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
