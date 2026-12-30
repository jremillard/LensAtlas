# Ultra-short-throw projection lens with two mirrors, f/2.4, example 2

- lens: US11029586B2/example-2
- source: US11029586B2
- example: Table 2 (numerical example 2) in text.md
- type: projection lens with mirrors
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -6.1
- f_number: 2.4
- half_field_deg: 68.8
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens with 11 lenses, a concave aspheric mirror and a convex aspheric mirror, for a screen
814 mm away. A real picture lies between the lenses and the mirrors. By Canon Kabushiki Kaisha, from
the patent "Optical system and image projection apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 814 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.8 degrees.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 409.29 | -115.68 | mirror | mirror |
| 2 | even asphere | 94.71 | 255 | mirror | mirror |
| 3 | even asphere | -138.1 | 2.5 | 1.649 / 52.4 | element 1 |
| 4 | even asphere | 70.63 | 12.11 | air |  |
| 5 | sphere | -135.03 | 7.06 | 1.439 / 94.7 | element 2 |
| 6 | sphere | -58.42 | 30.01 | air |  |
| 7 | sphere | 229.99 | 6.5 | 1.849 / 32 | element 3 |
| 8 | sphere | -1973.04 | 40.85 | air |  |
| 9 | sphere | 329.38 | 6.5 | 1.85 / 32 | element 4 |
| 10 | sphere | 361.14 | 65.01 | air |  |
| 11 | sphere | 54.05 | 6.76 | 1.531 / 57 | element 5 |
| 12 | sphere | -243.07 | 4.09 | air |  |
| 13 | sphere | infinity | 21.32 | air | stop |
| 14 | sphere | -77.64 | 3.18 | 1.885 / 37.9 | element 6 |
| 15 | sphere | 175.1 | 2 | air |  |
| 16 | sphere | 36.55 | 7.81 | 1.439 / 94.7 | element 7 |
| 17 | sphere | -47.16 | 4.4 | air |  |
| 18 | sphere | -39.7 | 1.5 | 1.853 / 32.5 | element 8 |
| 19 | sphere | 33.05 | 6.5 | 1.621 / 59 | cemented, element 9 |
| 20 | sphere | 1910.01 | 2.03 | air |  |
| 21 | sphere | 60.98 | 6.5 | 1.893 / 20.4 | element 10 |
| 22 | sphere | 1427.68 | 25.74 | air |  |
| 23 | even asphere | 334.36 | 6.5 | 1.565 / 62.6 | element 11 |
| 24 | even asphere | -48.8 | 4.25 | air |  |
| 25 | sphere | infinity | 37 | 1.516 / 64 | prism |
| 26 | sphere | infinity | 19.5 | 1.841 / 24.6 | prism |
| 27 | sphere | infinity | 8.5 | air |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.33642E-04 | 2.8215E-06 | -4.19096E-07 | 2.64321E-09 | 2.86834E-11 | -1.62285E-13 | -2.43833E-15 | 7.01885E-19 | 1.19032E-20 | 1.31361E-21 | 1.53011E-23 | 1.13026E-26 | -1.57045E-27 | -3.25104E-30 | 0 |
| 2 | 0 | 0 | 0 | -2.74439E-07 | 0 | 5.77956E-12 | 0 | -9.97058E-16 | 0 | -3.6752E-19 | 0 | 7.17674E-23 | 0 | -6.15038E-27 | 0 | 0 |
| 3 | 0 | 0 | 0 | 3.33494E-06 | 0 | -1.80288E-09 | 0 | 1.79442E-12 | 0 | -6.3778E-16 | 0 | 1.98179E-26 | 0 | -4.65576E-24 | 0 | 0 |
| 4 | 0 | 0 | 0 | 1.16284E-06 | 0 | -1.48971E-09 | 0 | 1.93172E-12 | 0 | -7.38968E-16 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | 0 | 0 | 0 | -1.24788E-05 | 0 | -1.35682E-08 | 0 | 3.84487E-11 | 0 | -1.62644E-13 | 0 | 2.35E-16 | 0 | 1.76957E-19 | 0 | -1.80338E-22 |
| 24 | 0 | 0 | 0 | -7.09397E-06 | 0 | -4.55208E-09 | 0 | -1.42999E-11 | 0 | 9.25963E-14 | 0 | -3.85513E-16 | 0 | 7.53107E-19 | 0 | -3.05828E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -6.1 | mm | 0.015 | printed | Table 2 in text.md |
| image | distance of the image from the last surface | object at 814 mm | 8.5 | mm | 0.25 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is described from the screen to the display, as in the patent. The real light goes the
  other way.
- The picture lies on one side of the axis only.
- The terms A to P of the patent belong to the powers 2 to 16 of the height.
- A plane without a function behind mirror 1 is left out.
- The calculated image lies 0.18 mm in front of the printed place. The indices are printed with
  three decimals only, which can make this difference; the focal length agrees to 0.2 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
