# Catadioptric lithography lens for 157 nm, NA 0.8

- lens: US6717746B2/table-3
- source: US6717746B2
- example: Tables 3 and 4, FIG. 2, in text.md
- type: lithography, mirrors and lenses
- elements: 21
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.2
- numerical_aperture: 0.8
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer steppers with ultraviolet light of 157 nm, by Carl Zeiss Semiconductor
Manufacturing Technologies, from the patent "Catadioptric reduction lens". The light goes through a
few lenses to a concave mirror and back, makes a picture in between and is then focused on the
wafer. All lenses are of calcium fluoride. The lenses next to the mirror are passed twice, so they
have a row for each pass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index of calcium fluoride at about 157 nm, the only wavelength of
  the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 36 from surface 1.
- Stop: surface 46.
- Numerical aperture at the object 0.16.
- Field: not given.
- Image: surface 61, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | sphere | 333.2125 | 20.765 | 1.55841 |  |
| 3 | sphere | 3917.6389 | 94.111 | air |  |
| 4 | sphere | infinity | 0 | mirror | folding mirror, drawn straight |
| 5 | sphere | infinity | -148.134 | air |  |
| 6 | sphere | -595.2534 | -32.134 | 1.55841 |  |
| 7 | sphere | 331.1147 | -5.488 | air |  |
| 8 | sphere | 312.7988 | -10 | 1.55841 |  |
| 9 | sphere | -682.8537 | -300 | air |  |
| 10 | sphere | 264.3436 | -10.244 | 1.55841 |  |
| 11 | even asphere | 731.0776 | -28.293 | air |  |
| 12 | sphere | 191.6338 | -10.048 | 1.55841 |  |
| 13 | sphere | 479.5908 | -19.231 | air |  |
| 14 | sphere | 254.9692 | 19.231 | mirror | concave mirror |
| 15 | sphere | 479.5908 | 10.048 | 1.55841 |  |
| 16 | sphere | 191.6338 | 28.293 | air |  |
| 17 | even asphere | 731.0776 | 10.244 | 1.55841 |  |
| 18 | sphere | 264.3436 | 300 | air |  |
| 19 | sphere | -682.8537 | 10 | 1.55841 |  |
| 20 | sphere | 312.7988 | 5.488 | air |  |
| 21 | sphere | 331.1147 | 32.134 | 1.55841 |  |
| 22 | sphere | -595.2534 | 146.316 | air |  |
| 23 | sphere | infinity | 0 | mirror | folding mirror, drawn straight |
| 24 | sphere | infinity | -112.857 | air |  |
| 25 | sphere | -660.9668 | -23.061 | 1.55841 |  |
| 26 | sphere | 556.187 | -10 | air |  |
| 27 | sphere | infinity | -116.403 | air |  |
| 28 | sphere | -226.5082 | -31.75 | 1.55841 |  |
| 29 | even asphere | -3414.2334 | -25.118 | air |  |
| 30 | sphere | -3354.8183 | -10 | 1.55841 |  |
| 31 | even asphere | -314.6991 | -217.591 | air |  |
| 32 | sphere | -233.5958 | -36.833 | 1.55841 |  |
| 33 | sphere | 960.2043 | -32.347 | air |  |
| 34 | sphere | 5805.6084 | -10.002 | 1.55841 |  |
| 35 | even asphere | -240.7709 | -42.339 | air |  |
| 36 | sphere | 169.2097 | -20.906 | 1.55841 |  |
| 37 | sphere | -286.7201 | -11.548 | air |  |
| 38 | sphere | -478.5727 | -34.563 | 1.55841 |  |
| 39 | sphere | 301.8036 | -1 | air |  |
| 40 | sphere | -355.1135 | -27.749 | 1.55841 |  |
| 41 | sphere | 1378.0763 | -56.211 | air |  |
| 42 | even asphere | -415.3177 | -10 | 1.55841 |  |
| 43 | sphere | -256.9507 | -15.209 | air |  |
| 44 | sphere | -559.769 | -26.859 | 1.55841 |  |
| 45 | sphere | 479.6752 | -10.5 | air |  |
| 46 | sphere | infinity | 9.493 | air | stop |
| 47 | even asphere | -174.1879 | -35.568 | 1.55841 |  |
| 48 | sphere | -7171.0639 | -32.651 | air |  |
| 49 | sphere | 183.6755 | -13.552 | 1.55841 |  |
| 50 | sphere | 255.5654 | -2.314 | air |  |
| 51 | sphere | -242.4305 | -34.829 | 1.55841 |  |
| 52 | even asphere | 9821.8721 | -1.424 | air |  |
| 53 | sphere | -157.8195 | -22.524 | 1.55841 |  |
| 54 | sphere | -257.803 | -1.108 | air |  |
| 55 | sphere | -125.4426 | -52.232 | 1.55841 |  |
| 56 | sphere | -545.5697 | -1.264 | air |  |
| 57 | even asphere | -182.4345 | -19.685 | 1.55841 |  |
| 58 | sphere | 3491.0716 | -1.1 | air |  |
| 59 | sphere | infinity | -10 | 1.55841 |  |
| 60 | sphere | infinity | -8.042 | air |  |
| 61 | sphere | infinity |  |  | image |

The number in the material column is the index at 157 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 0 | 6.1332E-09 | -6.4063E-14 | -4.5499E-18 | -2.3621E-22 | 2.4653E-26 | -3.8399E-30 |
| 17 | 0 | 6.1332E-09 | -6.4063E-14 | -4.5499E-18 | -2.3621E-22 | 2.4653E-26 | -3.8399E-30 |
| 29 | 0 | 3.5716E-09 | -2.9481E-13 | 5.3916E-18 | 4.407E-23 | 5.4581E-27 | -7.3136E-31 |
| 31 | 0 | -1.881E-08 | 2.0385E-13 | -1.4483E-18 | -5.4964E-22 | 1.5447E-26 | 1.0845E-30 |
| 35 | 0 | -1.6228E-08 | -2.1449E-13 | -2.4296E-17 | 4.2715E-21 | -5.4242E-25 | 3.1678E-29 |
| 42 | 0 | 1.7399E-08 | -7.3701E-13 | -3.4088E-17 | 1.1643E-21 | -4.5566E-26 | 1.2003E-30 |
| 47 | 0 | 3.9491E-09 | -5.1757E-14 | -4.28E-18 | 6.4019E-22 | -1.0309E-25 | -7.9826E-30 |
| 52 | 0 | -1.7053E-08 | 8.0221E-13 | -8.4651E-17 | 7.3497E-21 | -5.0447E-25 | 9.0347E-30 |
| 57 | 0 | 1.3027E-07 | 4.8555E-12 | -2.2801E-15 | 3.5482E-19 | -5.9522E-23 | 1.5762E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 0.8 |  | 0.008 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that the stop is in front of a negative meniscus lens whose concave side
  faces the image. Surface 46, the plane row in front of that lens, is taken for it.
- Field: the patent gives 22 mm x 7 mm on the wafer, outside the axis, and not where it lies.
- Magnification: not printed. It follows from the table, 5 times smaller. The numerical aperture at
  the object is calculated with it.
- With NA 0.8 the light on the axis meets in one point within less than a tenth of a wavelength, so
  the table is right.
- The patent turns the light with flat mirrors. Its table is drawn straight, without the angles.
- The table was read by an AI from the text of the patent and traced before it was taken.
