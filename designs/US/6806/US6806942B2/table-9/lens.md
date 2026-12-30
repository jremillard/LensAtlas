# Lithography lens for the mercury i line, NA 0.7, 3 aspheric surfaces

- lens: US6806942B2/table-9
- source: US6806942B2
- example: Table 9, FIG. 10, in text.md
- type: lithography, lenses
- elements: 28
- surfaces: sphere, even asphere
- materials: FK5, LF5, one index each
- configurations: 1
- object: finite
- magnification: -0.25
- numerical_aperture: 0.7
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
- The index at 365.5 nm, the wavelength of the patent: FK5 1.50393369 and LF5 1.61906768. The gas
  between the lenses has an index of its own in the table: L710 0.999982.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32 from surface 1, in a medium L710.
- Stop: surface 38.
- Numerical aperture at the object 0.175.
- Field: object heights up to 54.41.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9.331875137 | L710 |  |
| 2 | 340.551527021 | 39.715891248 | FK5 | asphere |
| 3 | -186.309929743 | 0.75 | L710 |  |
| 4 | 141.542483671 | 33.383357176 | FK5 |  |
| 5 | -163.899893068 | 2.610573086 | L710 |  |
| 6 | -123.871118429 | 7 | FK5 | asphere |
| 7 | 95.611801386 | 22.280386062 | L710 |  |
| 8 | -250.168881171 | 7 | FK5 |  |
| 9 | 133.629519296 | 24.530065417 | L710 |  |
| 10 | -128.592330546 | 7 | FK5 |  |
| 11 | 435.996432153 | 13.632837749 | L710 |  |
| 12 | -327.49628989 | 13.886025688 | FK5 |  |
| 13 | -155.059472033 | 0.75 | L710 |  |
| 14 | -440.82652734 | 15.677208019 | FK5 |  |
| 15 | -179.925282435 | 0.75 | L710 |  |
| 16 | 341.908495115 | 33.200091325 | FK5 |  |
| 17 | -255.826237407 | 0.75 | L710 |  |
| 18 | 178.301539478 | 33.239991729 | FK5 |  |
| 19 | -1226.293037186 | 0.75 | L710 |  |
| 20 | 194.943899883 | 28.359618223 | FK5 |  |
| 21 | -749.005002551 | 0.75 | L710 | asphere |
| 22 | 271.050782514 | 7 | FK5 |  |
| 23 | 105.634522505 | 28.202734052 | L710 |  |
| 24 | -306.029742311 | 7 | FK5 |  |
| 25 | 150.004855021 | 22.462721757 | L710 |  |
| 26 | -187.32955554 | 7 | FK5 |  |
| 27 | 304.969854455 | 35.116466032 | L710 |  |
| 28 | -81.033917535 | 7 | FK5 |  |
| 29 | -2073.312944549 | 6.385902439 | L710 |  |
| 30 | -442.663004679 | 32.545158129 | FK5 |  |
| 31 | -134.81976761 | 0.75 | L710 |  |
| 32 | -1759.111734795 | 40.360645854 | FK5 |  |
| 33 | -162.361009862 | 0.75 | L710 |  |
| 34 | -18055.541517736 | 48.544948355 | FK5 |  |
| 35 | -158.866051572 | 1.645215163 | L710 |  |
| 36 | -156.407134239 | 12 | LF5 |  |
| 37 | -6393.529232283 | 6.6 | L710 |  |
| 38 | infinity | 1 | L710 | diaphragm |
| 39 | 817.305563716 | 54.187957856 | FK5 |  |
| 40 | -220.943401929 | 2.092015373 | L710 |  |
| 41 | -214.391627564 | 12 | LF5 |  |
| 42 | -436.013733754 | 0.75 | L710 |  |
| 43 | 481.940058078 | 41.665592502 | FK5 |  |
| 44 | -670.182657522 | 0.75 | L710 |  |
| 45 | 409.406477442 | 12 | LF5 |  |
| 46 | 187.02483205 | 1.409033148 | L710 |  |
| 47 | 188.788044323 | 58.072022509 | FK5 |  |
| 48 | 10342.156208557 | 0.75 | L710 |  |
| 49 | 261.200133621 | 27.412944131 | FK5 |  |
| 50 | 769.684170935 | 0.75 | L710 |  |
| 51 | 189.162055169 | 24.892089316 | FK5 |  |
| 52 | 349.166399485 | 0.75 | L710 |  |
| 53 | 162.346317469 | 54.86850882 | FK5 |  |
| 54 | 914.235997056 | 4.515179029 | L710 |  |
| 55 | infinity | 94.622944676 | FK5 |  |
| 56 | infinity | 0.8 | L710 |  |
| 57 | infinity | 4 | FK5 |  |
| 58 | infinity | 12 | L710 |  |

FK5 is FK5 with the index 1.50393369; LF5 is LF5 with the index 1.61906768. L710 is air with the
index 0.999982.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.27733171E-07 | -5.0043717E-12 | 3.30032423E-16 | 9.45747416E-21 | -8.90830573E-24 | 2.19646028E-27 |
| 6 | 0 | 1.18195961E-07 | 3.80599397E-12 | -2.47232851E-15 | 5.6119565E-19 | -8.6602859E-23 | 6.89083138E-27 |
| 21 | 0 | 4.49761819E-08 | -1.61311907E-12 | 2.03519674E-16 | -2.44484189E-20 | 2.03153768E-24 | -6.76960872E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| image | paraxial image behind the last surface of the table |  | 12 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The separate plane in the wide part near the wafer is taken.
- The numerical aperture is not printed for this table. 0.7 fits the printed half diameters of the
  lenses, and the text prefers more than 0.65.
- Aperture: the numerical aperture at the object is the one at the image times the magnification.
- Field: the printed half diameter of the object plane.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.03 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
