# Cinema zoom lens with an intermediate image, 33 elements, 7.264 to 2100.036 mm, f/1.45 to 14.1

- lens: US7012759B2/fig-63
- source: US7012759B2
- example: Tables for Figs. 63 and 64 in text.md
- type: cinema zoom lens
- elements: 33
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 7
- object: infinity
- focal_length_mm: -2100.036 to -7.264
- f_number: 1.45 to 14.1
- wavelength_um: 0.5876
- reading: AI

## Description

A cinema zoom lens by Panavision from the patent "Zoom lens system". It has a very large zoom range,
about 289 to 1: a first zoom part makes an intermediate image, and a second zoom part behind it
magnifies this image. It has 33 elements and 2 aspheric surfaces and one diffractive surface. The
table gives 7 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d10 | d17 | d24 | d47 | d53 | d56 | d66 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.264 | 1.45 | 3.154 | 271.009 | 2.35 | 4.632 | 105.364 | 1.55 | 4.969 |
| 2 | -12.117 | 1.45 | 50.878 | 213.056 | 12.345 | 5.482 | 104.868 | 1.55 | 4.799 |
| 3 | -35.98 | 1.45 | 126.861 | 113.646 | 35.982 | 4.658 | 105.482 | 1.55 | 4.853 |
| 4 | -81.979 | 1.45 | 163.46 | 61.255 | 51.876 | 5.264 | 104.798 | 1.55 | 4.815 |
| 5 | -145.198 | 1.45 | 167.963 | 10.607 | 97.922 | 6.015 | 103.775 | 1.55 | 5.202 |
| 6 | -729.922 | 9.4 | 167.403 | 68.828 | 40.276 | 53.226 | 14.725 | 43.752 | 4.818 |
| 7 | -2100.036 | 14.1 | 168.654 | 3.277 | 104.616 | 73.878 | 2.05 | 35.462 | 5.114 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -731.222 | 10 | 1.80349 / 30.4 | LASF32, element 1 |
| 2 | 390.798 | 15.991 | air |  |
| 3 | 827.075 | 22.5 | 1.5168 / 64.17 | diffractive, BK7, element 2 |
| 4 | -1021.418 | 0.1 | air |  |
| 5 | 1257.463 | 19.6 | 1.5168 / 64.17 | BK7, element 3 |
| 6 | -780.16 | 0.1 | air |  |
| 7 | 436.979 | 24.3 | 1.5168 / 64.17 | BK7, element 4 |
| 8 | -835.454 | 0.1 | air |  |
| 9 | 170.301 | 28.5 | 1.5168 / 64.17 | BK7, element 5 |
| 10 | 655.827 | d10 | air |  |
| 11 | 278.083 | 2.65 | 1.7725 / 49.6 | S-LAH66, element 6 |
| 12 | 60.022 | 12.668 | air | asphere |
| 13 | 277.706 | 2.9 | 1.7725 / 49.6 | S-LAH66, element 7 |
| 14 | 98.325 | 19.233 | air |  |
| 15 | -70.105 | 3.05 | 1.7725 / 49.6 | S-LAH66, element 8 |
| 16 | 234.965 | 14.1 | 1.84666 / 23.78 | S-TIH53, element 9 |
| 17 | -127.001 | d17 | air |  |
| 18 | -404.763 | 9.2 | 1.497 / 81.55 | S-FPL51, element 10 |
| 19 | -80.933 | 0.126 | air |  |
| 20 | 157.36 | 15.65 | 1.497 / 81.55 | S-FPL51, element 11 |
| 21 | -99.532 | 2.75 | 1.801 / 34.97 | S-LAM66, element 12 |
| 22 | -284.625 | 10.687 | air |  |
| 23 | 76.3 | 7.9 | 1.497 / 81.55 | S-FPL51, element 13 |
| 24 | 118.669 | d24 | air |  |
| 25 | infinity | 6.8 | air | stop |
| 26 | -34.999 | 6.5 | 1.60562 / 43.93 | BAF4, element 14, asphere |
| 27 | 54.435 | 0.106 | air |  |
| 28 | 55.347 | 4.05 | 1.7552 / 27.52 | S-TIH4, element 15 |
| 29 | 158.504 | 4.934 | air |  |
| 30 | -64.093 | 5.05 | 1.80518 / 25.43 | S-TIH6, element 16 |
| 31 | -39.812 | 2.24 | air |  |
| 32 | 56.945 | 10.9 | 1.456 / 90.29 | S-FPL52, element 17 |
| 33 | -43.914 | 2.15 | 1.801 / 34.97 | S-LAM66, element 18 |
| 34 | -61.923 | 2.158 | air |  |
| 35 | 106.356 | 2.1 | 1.801 / 34.97 | S-LAM66, element 19 |
| 36 | 30.35 | 11.6 | 1.497 / 81.55 | S-FPL51, element 20 |
| 37 | 151.277 | 78.89 | air |  |
| 38 | 57.056 | 9.67 | 1.80518 / 25.43 | SF6, element 21 |
| 39 | -603.641 | 20.924 | air |  |
| 40 | -22.693 | 19.75 | 1.801 / 34.97 | S-LAM66, element 22 |
| 41 | -34.224 | 5.803 | air |  |
| 42 | -129.563 | 12.646 | 1.497 / 81.55 | S-FPL51, element 23 |
| 43 | -52.914 | 0.152 | air |  |
| 44 | 59.828 | 5.419 | 1.497 / 81.55 | S-FPL51, element 24 |
| 45 | -209.08 | 0.1 | air |  |
| 46 | 37.693 | 6.143 | 1.741 / 52.64 | S-LAL61, element 25 |
| 47 | 177.702 | d47 | air |  |
| 48 | -106.846 | 1.6 | 1.83479 / 42.73 | S-LAH55, element 26 |
| 49 | 21.576 | 6.448 | air |  |
| 50 | -27.697 | 6.65 | 1.801 / 34.97 | S-LAM66, element 27 |
| 51 | 7367.26 | 0.829 | air |  |
| 52 | 129.249 | 5.126 | 1.84666 / 23.78 | S-TIH53, element 28 |
| 53 | -46.358 | d53 | air |  |
| 54 | 538.505 | 1.5 | 1.801 / 34.97 | S-LAM66, element 29 |
| 55 | 95.344 | 11.395 | 1.603 / 65.44 | S-PHM53, element 30 |
| 56 | -60.65 | d56 | air |  |
| 57 | 87.009 | 5.185 | 1.4875 / 70.25 | S-FSL5, element 31 |
| 58 | -165.647 | 1.434 | air |  |
| 59 | -85.357 | 1.5 | 1.80518 / 25.43 | S-TIH6, element 32 |
| 60 | -1236.715 | 0.1 | air |  |
| 61 | 50.067 | 7.563 | 1.6968 / 55.53 | S-LAL14, element 33 |
| 62 | 539.692 | 18 | air |  |
| 63 | infinity | 13.537 | 1.51632 / 64.16 | plate, S-BSL7 |
| 64 | infinity | 2.051 | air |  |
| 65 | infinity | 33.841 | 1.60859 / 46.44 | plate, BAF52 |
| 66 | infinity | d66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.01925737 | -1.3531387E-07 | -1.5274225E-11 | -2.0209982E-14 | 5.4753514E-18 |
| 26 | -0.5574845 | -1.0833227E-06 | -9.1904879E-11 | -1.4775967E-13 | 6.5701323E-16 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -1.3208405E-05 | -8.1388151E-11 | -1.1460922E-14 | 5.6099855E-19 | -1.1441909E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.264 | mm | 0.0291 | printed | Tables for Figs. 63 and 64 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.969 | mm | 0.15 | printed | Tables for Figs. 63 and 64 in text.md |
| f_2 | focal length | position 2 | -12.117 | mm | 0.0485 | printed | Tables for Figs. 63 and 64 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 4.799 | mm | 0.15 | printed | Tables for Figs. 63 and 64 in text.md |
| f_3 | focal length | position 3 | -35.98 | mm | 0.144 | printed | Tables for Figs. 63 and 64 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 4.853 | mm | 0.15 | printed | Tables for Figs. 63 and 64 in text.md |
| f_4 | focal length | position 4 | -81.979 | mm | 0.328 | printed | Tables for Figs. 63 and 64 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 4.815 | mm | 0.15 | printed | Tables for Figs. 63 and 64 in text.md |
| f_5 | focal length | position 5 | -145.198 | mm | 0.581 | printed | Tables for Figs. 63 and 64 in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 5.202 | mm | 0.15 | printed | Tables for Figs. 63 and 64 in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 4.818 | mm | 0.15 | printed | Tables for Figs. 63 and 64 in text.md |
| f_7 | focal length | position 7 | -2100.036 | mm | 8.4 | printed | Tables for Figs. 63 and 64 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens makes an intermediate image and images it again, so the last image is upright and the
  focal length is negative. The patent prints the focal lengths without the sign.
- The table gives the names of the glasses only. The index and the Abbe number are those of the
  glass catalogs of the makers (Ohara, Schott, Hoya).
- The added phase of the diffractive surface 3 is printed in radians, as A1 p^2 + A2 p^4 and so on,
  with p in mm. C2, C4 and so on are these numbers times the wavelength (0.5876 um) divided by 2 pi.
  Without the diffractive surface the long focal lengths are far off, with it they fit; so the unit
  and the sign are right.
- The focal length is not an expected value at position 6 (printed -729.922, calculated -738.89). At
  such positions a change in the fifth decimal of an index shifts it, or the patent prints the value
  for an object at infinity.
- The image plane is the printed one. The paraxial focus is behind it (positive) or in front of it
  by 0.33 mm at position 7.
- The table was read by an AI from the text of the patent and traced before it was taken.
