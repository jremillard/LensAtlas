# Ultra-short-throw projection lens with two mirrors, f/2.4, example 1

- lens: US11029586B2/example-1
- source: US11029586B2
- example: Table 1 (numerical example 1) in text.md
- type: projection lens with mirrors
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -6.09
- f_number: 2.4
- half_field_deg: 68.7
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
- Half field: 68.7 degrees.
- Image: surface 28, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 362.59 | -125.28 | mirror | mirror |
| 2 | even asphere | 96.85 | 271 | mirror | mirror |
| 3 | even asphere | -73.24 | 2.5 | 1.583 / 59.4 | element 1 |
| 4 | even asphere | 105.1 | 9.13 | air |  |
| 5 | sphere | -120 | 6.55 | 1.487 / 70.2 | element 2 |
| 6 | sphere | -52.83 | 10.24 | air |  |
| 7 | sphere | 634.7 | 6.5 | 1.839 / 32.3 | element 3 |
| 8 | sphere | -1973.04 | 24.69 | air |  |
| 9 | sphere | 131.03 | 6.5 | 1.85 / 32 | element 4 |
| 10 | sphere | 219.92 | 64.25 | air |  |
| 11 | sphere | 68.56 | 6.5 | 1.496 / 66.8 | element 5 |
| 12 | sphere | -142.65 | 4 | air |  |
| 13 | sphere | infinity | 24.89 | air | stop |
| 14 | sphere | -70.08 | 3.63 | 1.877 / 36.4 | element 6 |
| 15 | sphere | 290.78 | 2 | air |  |
| 16 | sphere | 37.2 | 7.99 | 1.497 / 81.5 | element 7 |
| 17 | sphere | -49.59 | 4.62 | air |  |
| 18 | sphere | -39.9 | 1.5 | 1.857 / 33.1 | element 8 |
| 19 | sphere | 30.1 | 6.5 | 1.628 / 58.6 | cemented, element 9 |
| 20 | sphere | 424.31 | 2 | air |  |
| 21 | sphere | 63.41 | 6.5 | 1.893 / 20.4 | element 10 |
| 22 | sphere | -848.38 | 26.59 | air |  |
| 23 | even asphere | -1067.56 | 6.5 | 1.583 / 59.4 | element 11 |
| 24 | even asphere | -44.19 | 4.25 | air |  |
| 25 | sphere | infinity | 37 | 1.516 / 64 | prism |
| 26 | sphere | infinity | 19.5 | 1.841 / 24.6 | prism |
| 27 | sphere | infinity | 8.5 | air |  |
| 28 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.11407E-03 | 1.72358E-07 | -4.36141E-07 | 2.6431E-09 | 3.01797E-11 | -1.50664E-13 | -2.43902E-15 | -3.38832E-19 | -2.69629E-21 | 1.20965E-21 | 1.54068E-23 | 2.4378E-26 | -1.39806E-27 | -3.83102E-30 | 0 |
| 2 | 0 | 0 | 0 | -2.77041E-07 | 0 | 5.6082E-12 | 0 | -5.76048E-16 | 0 | -3.90997E-19 | 0 | 6.7372E-23 | 0 | -5.0966E-27 | 0 | 0 |
| 3 | 0 | 0 | 0 | 3.13061E-06 | 0 | -1.3637E-09 | 0 | 1.8958E-12 | 0 | -9.15675E-16 | 0 | 1.98179E-26 | 0 | -1.0943E-22 | 0 | 0 |
| 4 | 0 | 0 | 0 | 1.63954E-06 | 0 | -1.43103E-09 | 0 | 2.22485E-12 | 0 | -1.29293E-15 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | 0 | 0 | 0 | -1.22479E-05 | 0 | -1.26972E-08 | 0 | 4.07061E-11 | 0 | -1.59185E-13 | 0 | 2.35E-16 | 0 | 1.76957E-19 | 0 | -2.59501E-22 |
| 24 | 0 | 0 | 0 | -7.10503E-06 | 0 | -4.0002E-09 | 0 | -1.31081E-11 | 0 | 9.52609E-14 | 0 | -3.85513E-16 | 0 | 7.53107E-19 | 0 | -3.71658E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -6.09 | mm | 0.015 | printed | Table 1 in text.md |
| image | distance of the image from the last surface | object at 814 mm | 8.5 | mm | 0.02 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is described from the screen to the display, as in the patent. The real light goes the
  other way.
- The picture lies on one side of the axis only.
- The terms A to P of the patent belong to the powers 2 to 16 of the height.
- A plane without a function behind mirror 1 is left out.
- Example 3 is this lens with two plane mirrors at 45 degrees in the long space between mirror 2 and
  the first lens (94.54 + 120 + 56.42 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
