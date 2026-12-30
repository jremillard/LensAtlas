# Short-throw projection lens with a mirror, 125 times, example 1

- lens: US12736867B2/example-1
- source: US12736867B2
- example: Tables 1 to 3 in text.md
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
screen 152.435 to 283.999 mm away. By Seiko Epson Corporation, from the patent "Projection system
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
- Image: surface 37, plane.

| position | focal length | d24 | d26 | d28 | d36 |
|---|---|---|---|---|---|
| 1 | 1.6003 | 4.423 | 19.6419 | 4.4783 | -168 |
| 2 | 1.5971 | 1.5 | 22.4144 | 4.6289 | -152.4354 |
| 3 | 1.6187 | 15.0214 | 10 | 2.8 | -283.9986 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 31.06 | 1.51633 / 64.14 | prism |
| 2 | sphere | infinity | 0.5 | air |  |
| 3 | sphere | 35.2847 | 9.2979 | 1.497 / 81.54 | element 1 |
| 4 | sphere | -55.417 | 0.1 | air |  |
| 5 | sphere | 53.1915 | 13.2016 | 1.497 / 81.54 | element 2 |
| 6 | sphere | -24.9552 | 1.2 | 1.83481 / 42.73 | cemented, element 3 |
| 7 | sphere | 63.2923 | 0.2 | air |  |
| 8 | sphere | 24.336 | 7.1767 | 1.497 / 81.54 | element 4 |
| 9 | sphere | 380.3225 | 1.2 | 1.83481 / 42.73 | cemented, element 5 |
| 10 | sphere | 51.5712 | 0.2 | air |  |
| 11 | even asphere | 32.0905 | 4.5 | 1.58913 / 61.15 | element 6 |
| 12 | even asphere | -134.9471 | 0.1 | air |  |
| 13 | sphere | 61.5686 | 7.5914 | 1.519175 / 54.19 | element 7 |
| 14 | sphere | -25 | 2 | 1.83481 / 42.74 | cemented, element 8 |
| 15 | sphere | -29.8695 | 0.828 | air |  |
| 16 | sphere | -80.8658 | 1.2 | 1.83481 / 42.73 | element 9 |
| 17 | sphere | 30.8042 | 5.2958 | air |  |
| 18 | sphere | infinity | 45.1733 | air | stop |
| 19 | sphere | 73.9012 | 8.064 | 1.71736 / 29.5 | element 10 |
| 20 | sphere | -170.3392 | 35.8635 | air |  |
| 21 | sphere | 51.5474 | 8.2539 | 1.62004 / 36.26 | element 11 |
| 22 | sphere | 524.862 | 8.9325 | air |  |
| 23 | sphere | -39.9922 | 3 | 2.001 / 29.13 | element 12 |
| 24 | sphere | -349.9088 | d24 | air |  |
| 25 | even asphere | 38.8539 | 5.0842 | 1.5311 / 56 | element 13 |
| 26 | even asphere | 36.168 | d26 | air |  |
| 27 | even asphere | -35.772 | 4.5 | 1.5311 / 56 | element 14 |
| 28 | even asphere | 61.7301 | d28 | air |  |
| 29 | sphere | 353.5468 | 20 | 1.60311 / 60.64 | element 15 |
| 30 | sphere | -60 | 3 | 1.92286 / 20.88 | cemented, element 16 |
| 31 | sphere | -113.2468 | 82.4341 | air |  |
| 32 | even asphere | -65.3767 | 9.5 | 1.5311 / 56 | element 17 |
| 33 | even asphere | -44.9827 | -9.5 | mirror | mirror on the back of element 17 |
| 34 | even asphere | -65.3767 | -41.9443 | air |  |
| 35 | even asphere | 54.1015 | -6 | 1.5311 / 56 | element 18 |
| 36 | even asphere | 142.2508932 | d36 | air |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | -1.94128 | -1.38254E-05 | -2.83857E-08 | -4.72839E-11 | 4.24189E-13 | 0 | 0 | 0 |
| 12 | -6.719 | 6.71863E-06 | -1.8073E-08 | 1.11637E-11 | 4.04245E-13 | 0 | 0 | 0 |
| 25 | 0 | -1.99666E-05 | 2.95006E-09 | -4.4885E-12 | 3.69153E-15 | -1.40845E-18 | 0 | 0 |
| 26 | -2.149694228 | -1.75494E-05 | 7.63059E-09 | -3.11841E-12 | 6.69179E-16 | 0 | 0 | 0 |
| 27 | -0.341543841 | 1.05561E-05 | 1.54518E-09 | -5.0174E-12 | 2.3996E-15 | 8.79249E-19 | -1.20369E-21 | 3.39597E-25 |
| 28 | -34.55839799 | -1.0264E-05 | 8.21068E-09 | -5.35974E-12 | 1.55871E-15 | 3.19301E-19 | -3.97317E-22 | 7.66203E-26 |
| 32 | -0.770073098 | -2.89382E-07 | -1.03664E-09 | 7.69165E-13 | -2.08201E-16 | 0 | 0 | 0 |
| 33 | -0.673401 | 1.92201E-06 | -1.07675E-09 | 3.50601E-13 | -3.7954E-18 | -1.8259E-20 | -9.23744E-25 | 9.1159E-28 |
| 34 | -0.770073 | -2.89382E-07 | -1.03664E-09 | 7.69165E-13 | -2.08201E-16 | 0 | 0 | 0 |
| 35 | -0.729901 | 7.08541E-07 | 4.61815E-10 | -2.34494E-13 | 2.84518E-17 | -1.23445E-21 | 0 | 0 |
| 36 | -10 | 2.10912E-06 | -5.3139E-10 | 1.51858E-13 | -2.2642E-17 | 1.77694E-21 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | height of the picture on the screen (magnification 125 times the object height) | position 1, object height 11.8 | 1473 | mm | 3 | printed | Data of the projection system 3A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the liquid crystal panel to the screen, as in the patent. A real picture lies
  between the lenses and the mirror.
- Position 1 is the standard distance of the screen, 2 the short one, 3 the long one (168, 152.435,
  283.999 mm).
- By real rays the panel point 11.8 mm from the axis reaches the screen 1473.4 mm from the axis
  (printed 1473); the picture is sharp to about 1 mm there.
- The picture lies on one side of the axis only, and the lens behind the mirror is cut accordingly:
  only the part on the side of the light counts.
- The glasses are printed by name or by a code of index and Abbe number. The numbers for the names
  (OHARA, HOYA; ZEON E48R) are from the glass catalogs.
- Planes without a function in the table are left out and their spaces added.
- Three misprints of the lens table corrected with the sister example 3: radius of surface 14
  printed 25.0000, read as -25 (example 3 has -25); surface 20 printed 170.3392, read as -170.3392
  (-189.2361 there); surface 31 printed -13.2468, less than half its own half diameter of 41 mm,
  read as -113.2468 (one 1 lost). Then the picture is sharp to 0.3 mm, the magnification is 125.0 at
  all heights and the printed 1473 mm follow to 0.4 mm.
- The mirror radius is printed 44.9827 in the lens table and -44.9827 in the table of the aspheric
  terms; the second is right.
- Element 17 is a lens with a mirror on its back: the light passes it twice. The space behind the
  mirror is inside this element.
- In the table of the aspheric terms some cells are empty and the text does not tell which. The
  places were found by real rays: only this order gives a sharp picture of the printed size at all
  three distances and it is the order of example 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
