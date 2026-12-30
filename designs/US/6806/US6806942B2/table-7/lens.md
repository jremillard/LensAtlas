# Lithography lens for the mercury i line, NA 0.75, 3 aspheric surfaces

- lens: US6806942B2/table-7
- source: US6806942B2
- example: Table 7, FIG. 8, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: FK5, LLF1, LF5, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.75
- wavelength_um: 0.3655
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Carl Zeiss. It works with the light
of a mercury lamp at 365.5 nm and is corrected for a wide band around it. The beam has three wide
and two narrow places. 26 lenses and 2 flat plates. The glasses near the wafer are ones that do not
get darker in strong ultraviolet light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 365.5 nm, the wavelength of the patent: FK5 1.50393369, LLF1 1.57916392 and LF5
  1.61906768. The gas between the lenses has an index of its own in the table: L710 0.999982.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium L710.
- Stop: surface 38.
- Numerical aperture at the object 0.1875.
- Field: object heights up to 54.41.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.75 | L710 |  |
| 2 | 257.086302851 | 27.456447389 | FK5 | asphere |
| 3 | -209.777767013 | 5.733033666 | L710 |  |
| 4 | 2246.853389192 | 23.793787473 | FK5 |  |
| 5 | -138.529935896 | 11.758456054 | L710 |  |
| 6 | -146.562707269 | 7 | FK5 | asphere |
| 7 | 150.19886675 | 19.695432873 | L710 |  |
| 8 | -161.550278545 | 7 | FK5 |  |
| 9 | 230.213267801 | 21.66822926 | L710 |  |
| 10 | -135.020922361 | 7 | FK5 |  |
| 11 | 275.793524158 | 31.866782379 | L710 |  |
| 12 | -720.783416016 | 21.068987402 | FK5 |  |
| 13 | -197.724036374 | 0.75 | L710 |  |
| 14 | -2932.235141013 | 32.346252327 | FK5 |  |
| 15 | -202.687476756 | 0.75 | L710 |  |
| 16 | 556.989011171 | 44.824840928 | FK5 |  |
| 17 | -261.299354979 | 0.75 | L710 |  |
| 18 | 168.067932476 | 43.818178326 | FK5 |  |
| 19 | 2212.229044278 | 0.75 | L710 |  |
| 20 | 154.602221691 | 27.974537641 | FK5 |  |
| 21 | 511.109614775 | 1.427020587 | L710 | asphere |
| 22 | 203.750042471 | 10.957454904 | FK5 |  |
| 23 | 97.63702278 | 27.072757658 | L710 |  |
| 24 | 912.104284745 | 7 | LLF1 |  |
| 25 | 129.851178911 | 29.850899965 | L710 |  |
| 26 | -157.865355431 | 7 | LLF1 |  |
| 27 | 310.030976716 | 30.535116324 | L710 |  |
| 28 | -97.189133534 | 16.22540318 | LLF1 |  |
| 29 | 978.355427585 | 11.13138268 | L710 |  |
| 30 | -465.646326964 | 32.69610203 | FK5 |  |
| 31 | -175.840701401 | 1.107688422 | L710 |  |
| 32 | -1255.602600202 | 30.875369801 | FK5 |  |
| 33 | -206.718714998 | 0.75 | L710 |  |
| 34 | 625.328941866 | 55.961745005 | FK5 |  |
| 35 | -195.40610712 | 4.758523121 | L710 |  |
| 36 | -179.946479842 | 12 | LF5 |  |
| 37 | -326.560052532 | 6.6 | L710 |  |
| 38 | infinity | 1 | L710 | diaphragm |
| 39 | 880.27743148 | 37.59171599 | FK5 |  |
| 40 | -386.53756315 | 0.75 | L710 |  |
| 41 | -387.452099603 | 12 | LF5 |  |
| 42 | -486.582839626 | 0.75 | L710 |  |
| 43 | 338.819180262 | 55.758188246 | FK5 |  |
| 44 | -353.67703429 | 0.94212274 | L710 |  |
| 45 | -351.560711397 | 12 | LF5 |  |
| 46 | -2553.3051338 | 0.75 | L710 |  |
| 47 | 278.431299377 | 9.99999839 | LF5 |  |
| 48 | 141.274492122 | 1.449051032 | L710 |  |
| 49 | 142.560885188 | 56.685027449 | FK5 |  |
| 50 | 4205.079723653 | 0.75 | L710 |  |
| 51 | 125.23990917 | 24.63855939 | FK5 |  |
| 52 | 211.511418953 | 0.75 | L710 |  |
| 53 | 129.722868649 | 31.49945331 | FK5 |  |
| 54 | 933.062064234 | 4.174005465 | L710 |  |
| 55 | infinity | 40.807448591 | FK5 |  |
| 56 | infinity | 3 | L710 |  |
| 57 | infinity | 40 | FK5 |  |
| 58 | infinity | 10 | L710 |  |

FK5 is FK5 with the index 1.50393369; LLF1 is LLF1 with the index 1.57916392; LF5 is LF5 with the
index 1.61906768. L710 is air with the index 0.999982.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.56147159E-08 | -1.52606461E-11 | -2.08874252E-16 | -3.92787668E-20 | 1.72279373E-23 | -5.82399558E-28 |
| 6 | 0 | 2.20837511E-07 | 1.12020181E-11 | 1.81576327E-16 | 1.17156759E-19 | -6.17971012E-24 | -9.86320452E-28 |
| 21 | 0 | 3.8975856E-08 | -1.1827636E-12 | 6.47133946E-17 | -5.50034606E-21 | 3.40396458E-25 | -1.66626084E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | 10 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The numerical aperture is not printed for this table. 0.75 fits the printed half diameters of the
  lenses, and the text prefers more than 0.65.
- Aperture: the numerical aperture at the object is the one at the image times the magnification.
- Field: the printed half diameter of the object plane.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.01 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
