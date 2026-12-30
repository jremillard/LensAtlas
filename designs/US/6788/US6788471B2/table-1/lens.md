# Lithography lens for 157 nm, NA 0.75, table 1

- lens: US6788471B2/table-1
- source: US6788471B2
- example: Table 1, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.75
- wavelength_um: 0.1576
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Carl Zeiss, from the patent
"Projection exposure apparatus for microlithography". All lenses are of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 28.4713 from surface 1.
- Stop: surface 41.
- Numerical aperture at the object 0.1875.
- Field: image heights up to 9.014.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -115.7621 | 4.641 | 1.5584 |  |
| 2 | 213.181 | 4.2404 | air |  |
| 3 | 792.2783 | 12.3286 | 1.5584 |  |
| 4 | -136.4601 | 0.3315 | air |  |
| 5 | 1067.0745 | 11.0939 | 1.5584 |  |
| 6 | -181.7748 | 0.3315 | air |  |
| 7 | 378.1984 | 11.4883 | 1.5584 |  |
| 8 | -265.5741 | 0.3315 | air |  |
| 9 | 224.651 | 12.9746 | 1.5584 |  |
| 10 | -375.3866482477 | 0.3315 | air | asphere |
| 11 | 133.5672 | 13.6914 | 1.5584 |  |
| 12 | 71.0135 | 15.6747 | air |  |
| 13 | -337.663 | 4.641 | 1.5584 |  |
| 14 | 109.9077 | 14.0503 | air |  |
| 15 | -131.6748 | 4.641 | 1.5584 |  |
| 16 | 150.8187 | 20.8572 | air |  |
| 17 | -104.0376 | 4.641 | 1.5584 |  |
| 18 | -331.0819758972 | 6.1949 | air | asphere |
| 19 | -143.8077 | 10.1477 | 1.5584 |  |
| 20 | -93.3047 | 0.6281 | air |  |
| 21 | 5969.0673 | 19.7977 | 1.5584 |  |
| 22 | -134.8494 | 0.3315 | air |  |
| 23 | 263.7742 | 24.3807 | 1.5584 |  |
| 24 | -215.7957 | 48.1858 | air |  |
| 25 | 113.7579 | 20.6518 | 1.5584 |  |
| 26 | -2952.207 | 1.8185 | air |  |
| 27 | 122.746 | 14.5159 | 1.5584 |  |
| 28 | 75.1878 | 19.3036 | air |  |
| 29 | -201.8765 | 4.641 | 1.5584 |  |
| 30 | 212.72 | 12.0563 | air |  |
| 31 | -119.9368 | 4.641 | 1.5584 |  |
| 32 | 140.1595 | 26.4165 | air |  |
| 33 | -75.197 | 4.6924 | 1.5584 |  |
| 34 | 2139.9405 | 8.165 | air |  |
| 35 | -272.6518 | 12.5284 | 1.5584 |  |
| 36 | -115.0768 | 0.4687 | air |  |
| 37 | -5512.2722 | 23.6457 | 1.5584 |  |
| 38 | -144.7103 | 0.4584 | air |  |
| 39 | 970.7047 | 14.9265 | 1.5584 |  |
| 40 | -274.144 | -16.575 | air |  |
| 41 | infinity | 23.763 | air | stop |
| 42 | 571.8065 | 11.7771 | 1.5584 |  |
| 43 | -697.0709 | 0.3315 | air |  |
| 44 | 301.5827 | 22.9521 | 1.5584 |  |
| 45 | -274.0065 | 10.8509 | air |  |
| 46 | -146.5289 | 20.8507 | 1.5584 |  |
| 47 | -353.9458 | 12.8151 | air |  |
| 48 | -213.2199 | 11.9362 | 1.5584 |  |
| 49 | -145.9024 | 0.3321 | air |  |
| 50 | 112.5118 | 19.4075 | 1.5584 |  |
| 51 | 289.2105 | 0.5204 | air |  |
| 52 | 88.5495 | 18.2007 | 1.5584 |  |
| 53 | 163.9744 | 9.573 | air |  |
| 54 | 636.1889735727 | 8.0308 | 1.5584 | asphere |
| 55 | 275.3482 | 0.6374 | air |  |
| 56 | 90.0474 | 50.2333 | 1.5584 |  |
| 57 | 198.6691 | 4.0611 | air |  |
| 58 | infinity | 1.989 | 1.5584 |  |
| 59 | infinity | 7.956 | air |  |

The number in the material column is the index at 157.6 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.16728E-07 | -4.98736E-12 | 1.05871E-15 | -1.10882E-19 |
| 18 | 4.40349 | -1.93335E-08 | -5.16149E-12 | 1.76471E-17 | -8.44115E-20 |
| 54 | 0 | -6.86103E-09 | -3.01927E-12 | 4.16805E-16 | -2.2017E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.75. The one at the object is
  calculated with the magnification.
- Misprint: the thickness behind surface 32 is printed as 6.4165. 26.4165 is used. The distance from
  object to image is then the printed one, and the magnification is -0.2500.
- Field: 17 mm x 6 mm on the wafer. Half the diagonal is 9.014 mm.
- Index of the calcium fluoride: 1.5584, the value that Carl Zeiss prints in US6683729B1. The
  magnification and the image distance follow from it.
- With this correction the path difference on the axis at NA 0.75 is 0.026 of a wavelength, so the
  rest of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
