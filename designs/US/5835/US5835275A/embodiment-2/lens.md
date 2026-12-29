# Lithography lens with a concave mirror and an off-axis slit for 193 nm

- lens: US5835275A/embodiment-2
- source: US5835275A
- example: Example embodiment 2, Table 2, FIG. 3, in text.md
- type: lithography, mirrors and lenses
- elements: 22
- surfaces: sphere, mirror
- materials: fused silica, calcium fluoride, one index each
- configurations: 1
- object: finite
- magnification: 0.25001
- wavelength_um: 0.1934
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. The light goes through some
lenses to a concave mirror and back, makes an image beside the axis, and is focused on the wafer by
a second part with a flat mirror in front of the stop. Lenses of fused silica and calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 193.4 nm, the wavelength of the patent: SiO2 1.56019 and CaF2 1.50138.

## System

- Object at a distance of 60 from surface 1.
- Stop: surface 50.
- Numerical aperture at the object 0.15.
- Field: image heights up to 18.6.
- Image: surface 63, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -210 | 18 | SiO2 |  |
| 2 | sphere | -233.058 | 1.734 | air |  |
| 3 | sphere | 301.818 | 32.109 | CaF2 |  |
| 4 | sphere | -415.393 | 19.449 | air |  |
| 5 | sphere | 154862.242 | 15.248 | SiO2 |  |
| 6 | sphere | -528.109 | 5.46 | air |  |
| 7 | sphere | -316.309 | 18 | SiO2 |  |
| 8 | sphere | 275.57 | 74.064 | air |  |
| 9 | sphere | 342.313 | 48 | CaF2 |  |
| 10 | sphere | -248.024 | 1.806 | air |  |
| 11 | sphere | -250 | 20 | SiO2 |  |
| 12 | sphere | 3438.11 | 286.849 | air |  |
| 13 | sphere | 390.013 | 40 | CaF2 |  |
| 14 | sphere | -2017.162 | 22.849 | air |  |
| 15 | sphere | 421.041 | 20 | SiO2 |  |
| 16 | sphere | 230.317 | 47.916 | air |  |
| 17 | sphere | -222.542 | 20 | SiO2 |  |
| 18 | sphere | 988.626 | 7.27 | air |  |
| 19 | sphere | -11949.023 | 27.617 | CaF2 |  |
| 20 | sphere | -328.913 | 0.5 | air |  |
| 21 | sphere | 365.306 | 42.285 | SiO2 |  |
| 22 | sphere | -1713.365 | 160.144 | air |  |
| 23 | sphere | -283.704 | 30 | SiO2 |  |
| 24 | sphere | 1076.349 | 30.701 | air |  |
| 25 | sphere | -353.136 | -30.701 | mirror | concave mirror |
| 26 | sphere | 1076.349 | -30 | SiO2 |  |
| 27 | sphere | -283.704 | -160.144 | air |  |
| 28 | sphere | -1713.365 | -42.285 | SiO2 |  |
| 29 | sphere | 365.306 | -0.5 | air |  |
| 30 | sphere | -328.913 | -27.617 | CaF2 |  |
| 31 | sphere | -11949.023 | -7.27 | air |  |
| 32 | sphere | 988.626 | -20 | SiO2 |  |
| 33 | sphere | -222.542 | -47.916 | air |  |
| 34 | sphere | 230.317 | -20 | SiO2 |  |
| 35 | sphere | 421.041 | -22.849 | air |  |
| 36 | sphere | -2017.162 | -40 | CaF2 |  |
| 37 | sphere | 390.013 | -286.849 | air |  |
| 38 | sphere | 3438.11 | -20 | SiO2 |  |
| 39 | sphere | -250 | -1.806 | air |  |
| 40 | sphere | -248.024 | -48 | CaF2 |  |
| 41 | sphere | 342.313 | -4.064 | air |  |
| 42 | sphere | infinity | 180 | mirror | flat mirror, drawn straight |
| 43 | sphere | 506.214 | 34.041 | CaF2 |  |
| 44 | sphere | -256.332 | 3.017 | air |  |
| 45 | sphere | -250 | 20 | SiO2 |  |
| 46 | sphere | -1453.242 | 422.966 | air |  |
| 47 | sphere | infinity | -150 | mirror | flat mirror, drawn straight |
| 48 | sphere | -285.38 | -30 | SiO2 |  |
| 49 | sphere | -954.824 | -50 | air |  |
| 50 | sphere | infinity | -78.332 | air | stop |
| 51 | sphere | -220 | -45 | CaF2 |  |
| 52 | sphere | -2665.536 | -6.535 | air |  |
| 53 | sphere | -200 | -27.411 | SiO2 |  |
| 54 | sphere | -516.467 | -18.844 | air |  |
| 55 | sphere | 632.373 | -30 | SiO2 |  |
| 56 | sphere | -1060.585 | -19.112 | air |  |
| 57 | sphere | -553.788 | -45 | SiO2 |  |
| 58 | sphere | 5823.302 | -0.5 | air |  |
| 59 | sphere | -153.299 | -45 | SiO2 |  |
| 60 | sphere | -120 | -1.243 | air |  |
| 61 | sphere | -125.615 | -66 | SiO2 |  |
| 62 | sphere | 3036.218 | -17 | air |  |
| 63 | sphere | infinity |  |  | image |

SiO2 is fused silica with the index 1.56019; CaF2 is calcium fluoride with the index 1.50138. A
mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface of the table |  | -17 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of surface 45 is printed as -450.000 and works as -250.000. The radius of
  surface 19 is printed without the minus sign that the same surface has as number 31. With both
  changes the path difference falls to less than a tenth of a wavelength.
- The patent prints all thicknesses without sign. They are negative here where the light runs back.
- The patent turns the light with flat mirrors. Its table is drawn straight here, without the
  angles.
- Aperture: the patent does not print the numerical aperture. 0.6 at the image is taken, as in
  US5771125A by the same maker, and the table works with it.
- Field: the patent plots image heights of 5 and 18.6 mm. The slit lies outside the axis.
- Magnification: calculated from the table, not printed.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.07 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
