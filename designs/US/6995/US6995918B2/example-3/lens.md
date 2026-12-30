# Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.68

- lens: US6995918B2/example-3
- source: US6995918B2
- example: Example 3, Table 3, FIG. 6, in text.md
- type: lithography, mirrors and lenses
- elements: 13
- surfaces: sphere, even asphere, mirror
- materials: calcium fluoride, one index
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.68
- wavelength_um: 0.157
- reading: AI

## Description

A reducing lens for chip making, by Canon. Two mirrors and 11 lenses of calcium fluoride stand on
one straight axis. The field is an arc beside the axis, so the light passes beside the first mirror,
and no beam splitter is needed. An image is made on the way and focused on the wafer by the last
group of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The index at 157 nm, the wavelength of the patent: CaF2 1.56.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 72.674 from surface 1.
- Stop: surface 17.
- Numerical aperture at the object 0.17.
- Field: image heights up to 20.25.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -593.057 | 25.376 | CaF2 |  |
| 2 | even asphere | -320.774 | 1 | air |  |
| 3 | sphere | 463.082 | 27.632 | CaF2 |  |
| 4 | even asphere | -613.991 | 281.867 | air |  |
| 5 | even asphere | -109.249 | 18 | CaF2 |  |
| 6 | sphere | -961.687 | 9.159 | air |  |
| 7 | even asphere | -178.361 | -9.159 | mirror | concave mirror |
| 8 | sphere | -961.687 | -18 | CaF2 |  |
| 9 | even asphere | -109.249 | -266.071 | air |  |
| 10 | even asphere | 1622.171 | 305.23 | mirror | concave mirror |
| 11 | sphere | -1660.654 | 24.024 | CaF2 |  |
| 12 | even asphere | -365.238 | 1 | air |  |
| 13 | even asphere | 347.111 | 47 | CaF2 |  |
| 14 | sphere | -1881.176 | 410.002 | air |  |
| 15 | even asphere | 8178.667 | 26.178 | CaF2 |  |
| 16 | sphere | -212.848 | 75.049 | air |  |
| 17 | sphere | infinity | 15.536 | air | stop |
| 18 | even asphere | 268.041 | 33.816 | CaF2 |  |
| 19 | sphere | -186.462 | 1 | air |  |
| 20 | even asphere | 87.102 | 20.173 | CaF2 |  |
| 21 | sphere | 350.675 | 1 | air |  |
| 22 | even asphere | 156.475 | 21.218 | CaF2 |  |
| 23 | sphere | 86.116 | 6.639 | air |  |
| 24 | even asphere | 168.945 | 20.602 | CaF2 |  |
| 25 | sphere | -165.909 | 1 | air |  |
| 26 | even asphere | 105.283 | 20.915 | CaF2 |  |
| 27 | sphere | -743.988 | 12.141 | air |  |
| 28 | sphere | infinity |  |  | image |

CaF2 is calcium fluoride with the index 1.56. A mirror sends the light back into the material in
front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.25239 | -4.701121E-09 | -6.090134E-13 | -1.267089E-17 | 8.02917E-22 | -4.085486E-25 | 1.924786E-29 |
| 4 | 0 | -4.766887E-08 | 2.462294E-12 | -9.893034E-17 | 6.719603E-21 | -2.271393E-25 | 1.177205E-30 |
| 5 | 0 | 2.116808E-09 | -1.611319E-13 | 1.025091E-15 | 5.09115E-19 | -1.657547E-23 | 6.847636E-27 |
| 7 | 0 | -6.712584E-09 | -8.093063E-13 | 2.887582E-17 | 9.870124E-20 | -1.029026E-23 | 8.65476E-28 |
| 9 | 0 | 2.116808E-09 | -1.611319E-13 | 1.025091E-15 | 5.09115E-19 | -1.657547E-23 | 6.847636E-27 |
| 10 | 0 | 7.054971E-10 | 2.418241E-14 | 1.839107E-18 | -7.963029E-23 | 4.433871E-28 | 2.201312E-32 |
| 12 | 0 | 4.707819E-09 | -2.189427E-14 | 1.973642E-18 | -1.068343E-23 | -2.065745E-27 | 5.11872E-32 |
| 13 | 0 | 8.092928E-10 | -6.294695E-14 | 1.464461E-18 | 1.870403E-23 | -3.513181E-27 | 7.676071E-32 |
| 15 | 0 | -1.344505E-07 | 1.853632E-12 | 1.650439E-16 | -1.056871E-20 | -1.436354E-25 | -9.351577E-30 |
| 18 | 5.660213 | 2.805319E-08 | -5.963359E-11 | 5.837059E-17 | 8.48348E-19 | -2.758585E-22 | 2.006196E-26 |
| 20 | -0.5463452 | -1.33577E-07 | -8.743479E-13 | 4.818362E-15 | 2.569222E-20 | -2.770624E-22 | -8.035716E-26 |
| 22 | -1.401348 | -4.899966E-08 | 2.339115E-11 | -1.429818E-14 | -1.677957E-18 | 1.983183E-21 | -1.380364E-25 |
| 24 | 0 | 3.153044E-07 | -8.376396E-12 | 1.928547E-14 | -5.705932E-18 | -4.390899E-23 | 5.287086E-26 |
| 26 | 0.6648275 | -1.189888E-07 | 6.781855E-12 | -1.430235E-14 | 3.880028E-18 | 3.573891E-21 | 2.151859E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.68 |  | 0.0068 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the table leaves out the distance to the image. The calculated one is filled in. The
  whole length is 1185.0 mm with it, and the text says about 1185 mm.
- The index 1.56 of calcium fluoride (fluorite) is the one printed in the table.
- Aperture: the numerical aperture 0.68 at the image is printed. The one at the object is this times
  the magnification.
- Field: the text gives an arc with image heights from 11.25 to 20.25 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.06 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
