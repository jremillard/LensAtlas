# Zoom lens, 11 elements, 4.141 to 55.89 mm, f/1.44 to 1.84

- lens: US5940221A/example-7
- source: US5940221A
- example: Example 7, TABLE 19 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.141 to 55.89
- f_number: 1.44 to 1.84
- half_field_deg: 32.85 to 2.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co. Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 5 aspheric surfaces. The focal length is 4.141 to 55.89
mm at f/1.44 to 1.84, with a half field of 32.85 to 2.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.141 | 2000 | 1.44 | 32.85 | 0.7 | 20.525 | 7.5791 | 1.5015 | 3.50496 |
| 2 | 25.95 | 2000 | 1.57 | 5.4 | 15.415 | 5.81 | 3.6829 | 5.3978 | 3.501891 |
| 3 | 55.89 | 2000 | 1.84 | 2.55 | 18.717 | 2.508 | 6.1362 | 2.9445 | 3.498671 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.354 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 22.208 | 7.18 | 1.60311 / 60.7 | element 2 |
| 3 | 1417.369 | 0.2 | air |  |
| 4 | 22.548 | 4.88 | 1.6779 / 55.5 | element 3 |
| 5 | 76.322 | d5 | air |  |
| 6 | 76.322 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 5.62 | 3.22 | air |  |
| 8 | -8.885 | 0.8 | 1.66547 / 55.4 | element 5, asphere |
| 9 | 7.056 | 2.49 | 1.78472 / 25.7 | element 6 |
| 10 | -96.715 | d10 | air |  |
| 11 | 9.188 | 4.92 | 1.60602 / 57.8 | element 7, asphere |
| 12 | -11.671 | 0.95 | air | asphere |
| 13 | -17.818 | 0.8 | 1.80518 / 25.5 | element 8 |
| 14 | 26.042 | d14 | air |  |
| 15 | 12.591 | 0.8 | 1.68906 / 34 | element 9, asphere |
| 16 | 5.174 | 3.93 | 1.66547 / 55.4 | element 10 |
| 17 | -22.97 | d17 | air | asphere |
| 18 | infinity | 4 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 4.07743E-05 | -1.75215E-07 | -2.59908E-07 | -2.65678E-08 |
| 11 | 0 | -1.13492E-04 | -6.16718E-08 | -5.11408E-09 | 6.51619E-10 |
| 12 | 0 | 3.30354E-04 | -1.21222E-07 | 5.5682E-09 | 6.59348E-10 |
| 15 | 0 | -3.38462E-05 | 8.35196E-07 | 3.13446E-08 | -4.56078E-09 |
| 17 | 0 | 1.50338E-04 | 2.63736E-06 | -1.08798E-07 | -4.4247E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.141 | mm | 0.0166 | printed | Example 7, TABLE 19 in text.md |
| f_2 | focal length | position 2 | 25.95 | mm | 0.104 | printed | Example 7, TABLE 19 in text.md |
| f_3 | focal length | position 3 | 55.89 | mm | 0.224 | printed | Example 7, TABLE 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space d10 (19.02, 4.305 and 1.003) is too small. 1.505 mm is added here at every
  position, a value that the patent does not print; probably the diaphragm in front of the third
  group was left out of the table. With this one number all three printed focal lengths follow and
  the image stays in one place.
- The same holds for d14 (6.1891, 2.2929 and 4.7462), where 1.39 mm is added.
- The spaces are printed for an object at 2 m, so the lens file has the object there. The focal
  lengths are those at this setting.
- Position 2 is the one where the fourth lens group comes closest to the third.
- The table was read by an AI from the text of the patent and traced before it was taken.
