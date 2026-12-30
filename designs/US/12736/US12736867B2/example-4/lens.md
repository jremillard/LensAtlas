# Short-throw projection lens with a mirror, 125 times, example 4

- lens: US12736867B2/example-4
- source: US12736867B2
- example: Tables 10 to 12 in text.md
- type: projection lens with mirror
- elements: 18
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for three liquid crystal panels with 18 lenses and an aspheric concave mirror, for a
screen 150.213 to 293.38 mm away. By Seiko Epson Corporation, from the patent "Projection system and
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
- Stop: surface 18.
- Numerical aperture at the object 0.313.
- Field: object heights up to 11.8.
- Image: surface 38, plane.

| position | focal length | d24 | d26 | d28 | d37 |
|---|---|---|---|---|---|
| 1 | 1.861 | 4.9848 | 25.8203 | 16.3634 | -168 |
| 2 | 1.856 | 1.5 | 28.7472 | 16.9264 | -150.2128 |
| 3 | 1.879 | 18.0158 | 14.7861 | 14.3448 | -293.3796 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.06 | 1.51633 / 64.14 | prism |
| 2 | sphere | infinity | 0.5 | air |  |
| 3 | sphere | 35.0456 | 9.5857 | 1.497 / 81.54 | element 1 |
| 4 | sphere | -82.3845 | 0.15 | air |  |
| 5 | sphere | 47.1041 | 16.2301 | 1.497 / 81.54 | element 2 |
| 6 | sphere | -28.262 | 1.2 | 1.83481 / 42.73 | cemented, element 3 |
| 7 | sphere | 56.2828 | 0.2 | air |  |
| 8 | sphere | 23.5101 | 8.3358 | 1.497 / 81.54 | element 4 |
| 9 | sphere | -561.8839 | 1.2 | 1.83481 / 42.73 | cemented, element 5 |
| 10 | sphere | 55.1573 | 0.2 | air |  |
| 11 | even asphere | 35.6099 | 4.5 | 1.58913 / 61.15 | element 6 |
| 12 | even asphere | 790.1163 | 1.5424 | air |  |
| 13 | sphere | 190.2717 | 9.6606 | 1.51742 / 52.43 | element 7 |
| 14 | sphere | -17.0613 | 2 | 1.83481 / 42.74 | cemented, element 8 |
| 15 | sphere | -24.2849 | 0.15 | air |  |
| 16 | sphere | -115.1313 | 1.2 | 1.83481 / 42.73 | element 9 |
| 17 | sphere | 50.8279 | 4.5588 | air |  |
| 18 | sphere | infinity | 32.7756 | air | stop |
| 19 | sphere | 206.4084 | 7.8594 | 1.661899 / 30.94 | element 10 |
| 20 | sphere | -70.0227 | 65.4509 | air |  |
| 21 | sphere | 49.3229 | 9.2057 | 1.698675 / 51.41 | element 11 |
| 22 | sphere | 171.7382 | 7.1627 | air |  |
| 23 | sphere | -85.6703 | 3 | 2.001 / 29.13 | element 12 |
| 24 | sphere | 146.2723 | d24 | air |  |
| 25 | even asphere | 37.0939 | 5.6058 | 1.5311 / 56 | element 13 |
| 26 | even asphere | 36.292 | d26 | air |  |
| 27 | even asphere | -42.6206 | 4.5 | 1.5311 / 56 | element 14 |
| 28 | even asphere | 43.2026 | d28 | air |  |
| 29 | sphere | 254.5013 | 20 | 1.607793 / 60.94 | element 15 |
| 30 | sphere | -68.0557 | 3 | 1.92286 / 20.88 | cemented, element 16 |
| 31 | sphere | -114.0162 | 3.5287 | air |  |
| 32 | even asphere | 71.9288 | 6 | 1.5311 / 56 | element 17 |
| 33 | even asphere | 54.9756 | 52.0784 | air |  |
| 34 | even asphere | -27.4464 | -9.5 | mirror | mirror |
| 35 | sphere | infinity | -42.5784 | air |  |
| 36 | even asphere | 99.9351 | -6 | 1.5311 / 56 | element 18 |
| 37 | even asphere | 59.81524269 | d37 | air |  |
| 38 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 11 | -1.21463 | -1.31545E-05 | -7.44286E-09 | -1.2182E-10 | 7.96558E-13 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 1.34858E-05 | -7.13228E-10 | -8.89705E-11 | 7.11611E-13 | 0 | 0 | 0 | 0 | 0 |
| 25 | 0 | -4.08775E-06 | 1.30257E-09 | -1.60174E-11 | 2.1879E-14 | -2.9222E-17 | 4.94534E-20 | -6.28829E-23 | 4.12923E-26 | -1.06684E-29 |
| 26 | -0.413891498 | -3.40633E-06 | 1.64757E-09 | -1.41391E-11 | 3.21657E-15 | 4.1512E-17 | -8.00873E-20 | 6.8147E-23 | -2.8436E-26 | 4.70997E-30 |
| 27 | 0.056965865 | 3.08878E-05 | -6.88752E-08 | 1.5852E-10 | -2.50117E-13 | 2.60405E-16 | -1.80118E-19 | 8.19251E-23 | -2.27082E-26 | 2.94511E-30 |
| 28 | -4.135304852 | -1.68823E-06 | -6.69053E-09 | 1.32432E-12 | 4.57917E-14 | -1.09411E-16 | 1.17978E-19 | -6.81458E-23 | 2.04969E-26 | -2.52975E-30 |
| 32 | 0 | 2.21193E-05 | -7.37617E-08 | 8.84237E-11 | -5.20462E-14 | 1.44343E-17 | -9.15753E-22 | -2.66625E-25 | 0 | 0 |
| 33 | 0 | 7.21985E-06 | -4.57465E-08 | 5.00113E-11 | -2.12167E-14 | 1.94322E-18 | 1.04026E-21 | -2.3141E-25 | 0 | 0 |
| 34 | -0.841006 | 1.28662E-05 | -2.5829E-08 | 3.9601E-11 | -3.82664E-14 | 2.39667E-17 | -9.77579E-21 | 2.5133E-24 | -3.70566E-28 | 2.38895E-32 |
| 36 | 1.05301 | 1.77683E-05 | -5.97124E-08 | 9.10924E-11 | -7.57697E-14 | 3.85237E-17 | -1.24207E-20 | 2.49179E-24 | -2.85104E-28 | 1.42848E-32 |
| 37 | -13.8159847 | 5.07345E-06 | -1.55689E-08 | 2.02144E-11 | -1.40903E-14 | 6.14695E-18 | -1.74666E-21 | 3.16103E-25 | -3.3172E-29 | 1.53534E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | height of the picture on the screen (magnification 125 times the object height) | position 1, object height 11.8 | 1475 | mm | 12 | printed | Data of the projection system 3D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the liquid crystal panel to the screen, as in the patent. A real picture lies
  between the lenses and the mirror.
- Position 1 is the standard distance of the screen, 2 the short one, 3 the long one (168, 150.213,
  293.38 mm).
- By real rays the panel point 11.8 mm from the axis reaches the screen 1484.7 mm from the axis
  (printed 1475); the picture is sharp to about 1 mm there.
- The picture lies on one side of the axis only, and the lens behind the mirror is cut accordingly:
  only the part on the side of the light counts.
- The glasses are printed by name or by a code of index and Abbe number. The numbers for the names
  (OHARA, HOYA; ZEON E48R) are from the glass catalogs.
- Planes without a function in the table are left out and their spaces added.
- In the table of the aspheric terms some cells are empty and the text does not tell which. The
  places were found by real rays: only this order gives a sharp picture of the printed size at all
  three distances.
- Example 4: the picture comes out 0.7 % larger than printed, though sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
