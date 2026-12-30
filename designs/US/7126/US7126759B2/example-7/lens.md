# Zoom lens, 14 elements, 17.55 to 52.7 mm, f/2.89

- lens: US7126759B2/example-7
- source: US7126759B2
- example: Example 7, table 7 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 52.7
- f_number: 2.89
- half_field_deg: 41.64 to 15.59
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 3
aspheric surfaces. The focal length is 17.55 to 52.7 mm at f/2.89, with a half field of 41.64 to
15.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 2.89 | 41.64 | 42.2967 | 1.35 | 14.9747 | 38.59997 |
| 2 | 33.69 | 2.89 | 23.53 | 12.655 | 15.8828 | 9.1292 | 42.38029 |
| 3 | 52.7 | 2.89 | 15.59 | 1.75 | 26.9772 | 2.9945 | 50.7536 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.2416 | 2.5 | 1.744429 / 49.52 | element 1 |
| 2 | 24.4203 | 22.9869 | air | asphere |
| 3 | -73.2333 | 1.3 | 1.49782 / 82.52 | element 2 |
| 4 | 67.4284 | 3.802 | 1.80518 / 25.43 | element 3 |
| 5 | 191.7932 | d5 | air |  |
| 6 | 124.3238 | 5 | 1.6779 / 55.34 | element 4, asphere |
| 7 | -96.4073 | 0.1 | air |  |
| 8 | 73.8388 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 28.7333 | 5.2894 | 1.618 / 63.38 | element 6 |
| 10 | 214.2545 | 5.391 | air |  |
| 11 | 50.1522 | 5.3179 | 1.744429 / 49.52 | element 7, asphere |
| 12 | -423.1456 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 386.2371 | 3.9848 | 1.84666 / 23.78 | element 8 |
| 15 | -24.4665 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 135.0147 | 1.9 | air |  |
| 17 | -33.8942 | 1 | 1.804 / 46.58 | element 10 |
| 18 | 102.3985 | d18 | air |  |
| 19 | -295.8454 | 5 | 1.618 / 63.38 | element 11 |
| 20 | -29.594 | 0.1 | air |  |
| 21 | 251.4924 | 3 | 1.618 / 63.38 | element 12 |
| 22 | -69.5799 | 0.1 | air |  |
| 23 | 48.1915 | 5.0395 | 1.49782 / 82.52 | element 13 |
| 24 | -33.1614 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | 1010.0399 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 4.0515E-06 | 1.8073E-10 | 8.7562E-12 | -1.3557E-14 | 9.7404E-18 |
| 6 | 0 | -1.7303E-06 | 6.5544E-10 | 9.4494E-13 | 0 | 0 |
| 11 | 0 | 1.8401E-06 | -2.1686E-10 | 1.0549E-12 | -2.048E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 7, table 7 in text.md |
| f_2 | focal length | position 2 | 33.69 | mm | 0.135 | printed | Example 7, table 7 in text.md |
| f_3 | focal length | position 3 | 52.7 | mm | 0.211 | printed | Example 7, table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The space behind surface 10 is printed as 1.0047, which seems to be its value at the shortest
  distance: the lens group in front of it moves for focusing. For an object at infinity it must be
  5.391: this value is calculated from the printed focal lengths. With it all three focal lengths
  fit, and so do the magnifications of the lens groups that the patent prints. Examples 5, 6, 8 and
  11 print a value of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
