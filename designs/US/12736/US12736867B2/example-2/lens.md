# Short-throw projection lens with a mirror, 125 times, example 2

- lens: US12736867B2/example-2
- source: US12736867B2
- example: Tables 4 to 6 in text.md
- type: projection lens with mirror
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for three liquid crystal panels with 20 lenses and an aspheric concave mirror, for a
screen 149 to 299 mm away. By Seiko Epson Corporation, from the patent "Projection system and
projector with intermediate image formed between first and second optical systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 12 from surface 1.
- Stop: surface 20.
- Numerical aperture at the object 0.313.
- Field: object heights up to 11.8.
- Image: surface 41, plane.

| position | focal length | d23 | d27 | d33 | d35 | d37 | d40 |
|---|---|---|---|---|---|---|---|
| 1 | 1.7779 | 17.5493 | 1.9816 | 7.6021 | 9.7204 | 95.0272 | -168 |
| 2 | 1.7678 | 17.3144 | 1.5 | 7.6917 | 10.458 | 94.9165 | -149 |
| 3 | 1.8028 | 17.7167 | 3.1094 | 7.7992 | 8 | 95 | -299 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.06 | 1.51633 / 64.14 | prism |
| 2 | sphere | infinity | 0.5 | air |  |
| 3 | sphere | 26.6288 | 10.4696 | 1.497 / 81.54 | element 1 |
| 4 | sphere | -150.1579 | 0.1 | air |  |
| 5 | sphere | 25.5623 | 8.5438 | 1.497 / 81.54 | element 2 |
| 6 | sphere | -97.0389 | 1.2 | 1.83481 / 42.73 | cemented, element 3 |
| 7 | sphere | 85.4686 | 1.5 | air |  |
| 8 | even asphere | 66.935 | 9.2467 | 1.497 / 81.54 | element 4 |
| 9 | sphere | -15.9986 | 1.2 | 1.883 / 40.76 | cemented, element 5 |
| 10 | sphere | 41.6431 | 0.2 | air |  |
| 11 | sphere | 38.0827 | 4.003 | 1.58313 / 59.38 | element 6 |
| 12 | sphere | 318.3152 | 0.1 | air |  |
| 13 | sphere | 70.4405 | 8.421 | 1.48749 / 70.24 | element 7 |
| 14 | sphere | -22.3532 | 0.1 | air |  |
| 15 | sphere | -84.9967 | 7.3497 | 1.71736 / 29.5 | element 8 |
| 16 | sphere | -15.9906 | 1.2 | 1.90043 / 37.37 | cemented, element 9 |
| 17 | sphere | -36.1966 | 2 | air |  |
| 18 | sphere | -244.2902 | 1.2 | 1.83481 / 42.73 | element 10 |
| 19 | sphere | 97.6234 | 0.689 | air |  |
| 20 | sphere | infinity | 49.3148 | air | stop |
| 21 | sphere | 603.4243 | 1.5 | 1.48749 / 70.24 | element 11 |
| 22 | sphere | 30.3502 | 8.2708 | 1.603703 / 36.42 | cemented, element 12 |
| 23 | sphere | -159.7097 | d23 | air |  |
| 24 | sphere | 58.3785 | 5.2371 | 1.48749 / 70.24 | element 13 |
| 25 | sphere | 211.5489 | 8.4167 | air |  |
| 26 | sphere | -32.8105 | 3 | 1.834 / 37.16 | element 14 |
| 27 | sphere | -179.0439 | d27 | air |  |
| 28 | sphere | 65.8625 | 11.516 | 1.48749 / 70.24 | element 15 |
| 29 | sphere | -132.6893 | 8.2607 | air |  |
| 30 | sphere | 46.7969 | 8.1128 | 1.58036 / 39.63 | element 16 |
| 31 | sphere | 99.4438 | 11.4077 | air |  |
| 32 | sphere | -158.6923 | 3 | 1.845147 / 29.65 | element 17 |
| 33 | sphere | 86.1824 | d33 | air |  |
| 34 | even asphere | 528.0372 | 4.5 | 1.5311 / 56 | element 18 |
| 35 | even asphere | 33.7665 | d35 | air |  |
| 36 | even asphere | -380.2495 | 4.5 | 1.5311 / 56 | element 19 |
| 37 | even asphere | 104.5568 | d37 | air |  |
| 38 | even asphere | -42.5636 | -78.3294 | mirror | mirror |
| 39 | sphere | 69.4353 | -6 | 1.51633 / 64.14 | element 20 |
| 40 | sphere | 86.225 | d40 | air |  |
| 41 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 19.9808 | -3.51935E-05 | -3.84869E-08 | 1.64277E-10 | -2.73714E-13 | 0 | 0 | 0 |
| 34 | 0 | 1.29656E-06 | 1.765E-08 | -2.92156E-11 | 2.18211E-14 | -8.19357E-18 | 0 | 0 |
| 35 | -0.933898063 | -2.77972E-05 | 3.28971E-08 | -1.92879E-11 | 2.74697E-15 | 0 | 0 | 0 |
| 36 | 90 | -1.04601E-06 | 5.85943E-09 | -3.64606E-12 | 8.78722E-16 | 1.72449E-18 | -1.60803E-21 | 4.60964E-25 |
| 37 | -1 | -3.06455E-06 | 1.95488E-08 | -2.55133E-11 | 9.61539E-15 | 5.52402E-18 | -1.8257E-21 | -1.51405E-24 |
| 38 | -0.642670804 | 1.27431E-06 | -2.26894E-10 | 5.16584E-14 | 6.33283E-20 | -3.49736E-22 | -2.74244E-25 | 6.7807E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | height of the picture on the screen (magnification 125 times the object height) | position 1, object height 11.8 | 1475 | mm | 3 | printed | Data of the projection system 3B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the liquid crystal panel to the screen, as in the patent. A real picture lies
  between the lenses and the mirror.
- Position 1 is the standard distance of the screen, 2 the short one, 3 the long one (168, 149, 299
  mm).
- By real rays the panel point 11.8 mm from the axis reaches the screen 1473.4 mm from the axis
  (printed 1475); the picture is sharp to about 1 mm there.
- The picture lies on one side of the axis only, and the lens behind the mirror is cut accordingly:
  only the part on the side of the light counts.
- The glasses are printed by name or by a code of index and Abbe number. The numbers for the names
  (OHARA, HOYA; ZEON E48R) are from the glass catalogs.
- Planes without a function in the table are left out and their spaces added.
- Surface 36 is printed 380.2495 in the lens table and -380.2495 in the table of the aspheric terms;
  the second is right.
- In the table of the aspheric terms some cells are empty and the text does not tell which. The
  places were found by real rays: only this order gives a sharp picture of the printed size at all
  three distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
