# Short-throw projection lens with a mirror, 125 times, example 3

- lens: US12736867B2/example-3
- source: US12736867B2
- example: Tables 7 to 9 in text.md
- type: projection lens with mirror
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for three liquid crystal panels with 19 lenses and an aspheric concave mirror, for a
screen 152.252 to 286.893 mm away. By Seiko Epson Corporation, from the patent "Projection system
and projector with intermediate image formed between first and second optical systems".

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
- Image: surface 39, plane.

| position | focal length | d24 | d26 | d28 | d38 |
|---|---|---|---|---|---|
| 1 | 1.5796 | 4.7921 | 19.5776 | 4.9915 | -168 |
| 2 | 1.575 | 1.5 | 22.7642 | 5.097 | -152.2525 |
| 3 | 1.605 | 15.1106 | 10 | 3.2512 | -286.8933 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.06 | 1.51633 / 64.14 | prism |
| 2 | sphere | infinity | 0.5 | air |  |
| 3 | sphere | 34.7152 | 9.4162 | 1.497 / 81.54 | element 1 |
| 4 | sphere | -62.8985 | 1.9807 | air |  |
| 5 | sphere | 53.8953 | 11.5119 | 1.497 / 81.54 | element 2 |
| 6 | sphere | -26.7189 | 1.2 | 1.83481 / 42.73 | cemented, element 3 |
| 7 | sphere | 67.789 | 0.2 | air |  |
| 8 | sphere | 25.0001 | 7.4634 | 1.497 / 81.54 | element 4 |
| 9 | sphere | -14757.38 | 1.2 | 1.83481 / 42.73 | cemented, element 5 |
| 10 | sphere | 60.7035 | 0.2 | air |  |
| 11 | even asphere | 33.9317 | 4.5 | 1.58913 / 61.15 | element 6 |
| 12 | even asphere | -134.9471 | 0.1 | air |  |
| 13 | sphere | 57.8598 | 7.7518 | 1.51742 / 52.43 | element 7 |
| 14 | sphere | -25 | 2 | 1.83481 / 42.74 | cemented, element 8 |
| 15 | sphere | -31.5381 | 0.864 | air |  |
| 16 | sphere | -78.6821 | 1.2 | 1.83481 / 42.73 | element 9 |
| 17 | sphere | 31.105 | 5.2958 | air |  |
| 18 | sphere | infinity | 42.3388 | air | stop |
| 19 | sphere | 73.2019 | 9.4842 | 1.71736 / 29.5 | element 10 |
| 20 | sphere | -189.2361 | 37.4164 | air |  |
| 21 | sphere | 50.4199 | 8.7405 | 1.62004 / 36.26 | element 11 |
| 22 | sphere | 621.3861 | 9.1274 | air |  |
| 23 | sphere | -40.2892 | 3 | 2.001 / 29.13 | element 12 |
| 24 | sphere | -364.7079 | d24 | air |  |
| 25 | even asphere | 39.8225 | 5.7565 | 1.5311 / 56 | element 13 |
| 26 | even asphere | 35.6871 | d26 | air |  |
| 27 | even asphere | -35.4303 | 4.5 | 1.5311 / 56 | element 14 |
| 28 | even asphere | 54.9118 | d28 | air |  |
| 29 | sphere | 409.612 | 20 | 1.60311 / 60.64 | element 15 |
| 30 | sphere | -60 | 3 | 1.92286 / 20.88 | cemented, element 16 |
| 31 | sphere | -104.6127 | 30.9445 | air |  |
| 32 | even asphere | -168.6919 | 6 | 1.5311 / 56 | element 17 |
| 33 | even asphere | -141.4356 | 42.3866 | air |  |
| 34 | even asphere | -62.5238 | 9.5 | 1.5311 / 56 | element 18 |
| 35 | even asphere | -44.1497 | -9.5 | mirror | mirror on the back of element 18 |
| 36 | even asphere | -62.52380168 | -42.3866 | air |  |
| 37 | even asphere | 54.07103555 | -6 | 1.5311 / 56 | element 19 |
| 38 | even asphere | 135.5730803 | d38 | air |  |
| 39 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | -1.91488 | -1.36083E-05 | -2.36845E-08 | -8.21413E-11 | 3.81369E-13 | 0 | 0 | 0 |
| 12 | 5.29125 | 6.07214E-06 | -1.8391E-08 | -2.33402E-11 | 3.26482E-13 | 0 | 0 | 0 |
| 25 | 0 | -1.78027E-05 | 3.67433E-09 | -4.29777E-12 | 3.10285E-15 | -1.04151E-18 | 0 | 0 |
| 26 | -1.519076235 | -1.7047E-05 | 7.80702E-09 | -2.91996E-12 | 5.78482E-16 | 0 | 0 | 0 |
| 27 | -0.349123834 | 1.03122E-05 | 1.6369E-09 | -4.9272E-12 | 2.39811E-15 | 8.64974E-19 | -1.2077E-21 | 3.44046E-25 |
| 28 | -27.12785108 | -1.06456E-05 | 8.28855E-09 | -5.33059E-12 | 1.60459E-15 | 3.15854E-19 | -4.11577E-22 | 8.17257E-26 |
| 32 | 0 | 1.02713E-06 | -1.86783E-10 | 3.12588E-14 | 6.28338E-17 | 0 | 0 | 0 |
| 33 | 0 | -1.67537E-07 | 4.01405E-10 | 1.04096E-13 | 3.43985E-17 | 0 | 0 | 0 |
| 34 | -0.559655 | -6.36282E-07 | -9.06977E-10 | 8.38639E-13 | -2.33588E-16 | 0 | 0 | 0 |
| 35 | -0.680365 | 2.20181E-06 | -1.69823E-09 | 9.66601E-13 | -3.27157E-16 | 7.91655E-20 | -1.65069E-23 | 1.87002E-27 |
| 36 | -0.559655288 | -6.36282E-07 | -9.06977E-10 | 8.38639E-13 | -2.33588E-16 | 0 | 0 | 0 |
| 37 | -0.682127347 | 8.47829E-07 | 4.63957E-10 | -2.39127E-13 | 2.76459E-17 | -1.35352E-21 | 0 | 0 |
| 38 | -10 | 2.14102E-06 | -5.31612E-10 | 1.54943E-13 | -2.38642E-17 | 1.9675E-21 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | height of the picture on the screen (magnification 125 times the object height) | position 1, object height 11.8 | 1473 | mm | 3 | printed | Data of the projection system 3C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the liquid crystal panel to the screen, as in the patent. A real picture lies
  between the lenses and the mirror.
- Position 1 is the standard distance of the screen, 2 the short one, 3 the long one (168, 152.252,
  286.893 mm).
- By real rays the panel point 11.8 mm from the axis reaches the screen 1473.4 mm from the axis
  (printed 1473); the picture is sharp to about 1 mm there.
- The picture lies on one side of the axis only, and the lens behind the mirror is cut accordingly:
  only the part on the side of the light counts.
- The glasses are printed by name or by a code of index and Abbe number. The numbers for the names
  (OHARA, HOYA; ZEON E48R) are from the glass catalogs.
- Planes without a function in the table are left out and their spaces added.
- Element 18 is a lens with a mirror on its back: the light passes it twice. The space behind the
  mirror is inside this element.
- In the table of the aspheric terms some cells are empty and the text does not tell which. The
  places were found by real rays: only this order gives a sharp picture of the printed size at all
  three distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
