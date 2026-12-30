# Lithography lens for 248 nm, NA 0.73, 1/6, embodiment 4

- lens: US5986824A/embodiment-4
- source: US5986824A
- example: Table 4, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.16666666666666666
- numerical_aperture: 0.73
- wavelength_um: 0.2484
- reading: AI

## Description

A reduction lens for wafer steppers and scanners with ultraviolet light of 248 nm, by Nikon, from
the patent "Large NA projection lens system with aplanatic lens element for excimer laser
lithography".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the lens.

## System

- Object at a distance of 93.018166 from surface 1.
- Stop: surface 39.
- Numerical aperture at the object 0.12167.
- Field: image heights up to 13.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25.188902 | 1.508379 |  |
| 2 | -836.2144 | 5.955046 | air |  |
| 3 | 1911.64782 | 25.001126 | 1.508379 |  |
| 4 | -980.29408 | 7.199076 | air |  |
| 5 | 724.74283 | 27.025048 | 1.508379 |  |
| 6 | -425.71352 | 8.253075 | air |  |
| 7 | 1732.84484 | 28.308821 | 1.508379 |  |
| 8 | 2156.38721 | 6.911263 | air |  |
| 9 | 274.57266 | 27.299345 | 1.508379 |  |
| 10 | -701.08185 | 1.254086 | air |  |
| 11 | 587.17694 | 18 | 1.508379 |  |
| 12 | 132.14693 | 29.898912 | air |  |
| 13 | -236.92794 | 15 | 1.508379 |  |
| 14 | 205.60066 | 36.332079 | air |  |
| 15 | -797.94478 | 15 | 1.508379 |  |
| 16 | 197.43891 | 35.754563 | air |  |
| 17 | -154.20559 | 18 | 1.508379 |  |
| 18 | -911.37773 | 11.369718 | air |  |
| 19 | -280.44241 | 30.654295 | 1.508379 |  |
| 20 | -195.60995 | 2.091399 | air |  |
| 21 | -6648.19419 | 29.193838 | 1.508379 |  |
| 22 | -322.97879 | 1.286829 | air |  |
| 23 | 1189.6153 | 35.852434 | 1.508379 |  |
| 24 | -323.97408 | 1.000199 | air |  |
| 25 | 1105.22955 | 28.631753 | 1.508379 |  |
| 26 | -514.1185 | 1.000208 | air |  |
| 27 | 268.55323 | 25.000062 | 1.508379 |  |
| 28 | 696.798 | 1 | air |  |
| 29 | 181.99093 | 39.946087 | 1.508379 |  |
| 30 | 328.60609 | 5.667799 | air |  |
| 31 | 498.23912 | 20 | 1.508379 |  |
| 32 | 127.73538 | 35.789894 | air |  |
| 33 | -286.1495 | 15 | 1.508379 |  |
| 34 | 185.792 | 43.739207 | air |  |
| 35 | -131.11685 | 20 | 1.508379 |  |
| 36 | -2707.70296 | 14.39881 | air |  |
| 37 | -448.62719 | 51.458042 | 1.508379 |  |
| 38 | -199.64363 | 24.725376 | air |  |
| 39 | infinity | 10.178834 | air | stop |
| 40 | infinity | 34.031239 | 1.508379 |  |
| 41 | -336.88921 | 1.001916 | air |  |
| 42 | 2489.28283 | 27.886559 | 1.508379 |  |
| 43 | -568.31688 | 1 | air |  |
| 44 | 493.91664 | 25.001188 | 1.508379 |  |
| 45 | 245.83233 | 8.99027 | air |  |
| 46 | 306.42712 | 55.523092 | 1.508379 |  |
| 47 | -478.7702 | 1.000066 | air |  |
| 48 | 262.8404 | 29.61841 | 1.508379 |  |
| 49 | 683.83171 | 1.000021 | air |  |
| 50 | 155.92064 | 32.547455 | 1.508379 |  |
| 51 | 255.17935 | 1.000249 | air |  |
| 52 | 90.16409 | 43.474484 | 1.508379 |  |
| 53 | 64.32039 | 31.513226 | air |  |
| 54 | 152.67222 | 25.232236 | 1.508379 |  |
| 55 | infinity | 1.000117 | air |  |
| 56 | 949.82698 | 12.5 | 1.508379 |  |
| 57 | 57.23525 | 1.000587 | air |  |
| 58 | 51.10929 | 30.702088 | 1.508379 |  |
| 59 | 3126.64885 | 14.592194 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.1666666667 |  | 0.000667 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.73. The one at the object is
  calculated with the magnification.
- Misprint: the radius of surface 16 is printed as 179.43891. 197.43891 is used. Only so do the rays
  meet in one point.
- Field: the image field has a diameter of 26.6 mm.
- With this correction the path difference on the axis at NA 0.73 is 0.036 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
