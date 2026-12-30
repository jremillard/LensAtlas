# Zoom lens, 14 elements, 19.596 to 34 mm, f/2.88

- lens: US5721642A/embodiment-3
- source: US5721642A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 19.596 to 34
- f_number: 2.88
- half_field_deg: 47.675 to 32.16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 14 elements and 1 aspheric
surface. The focal length is 19.596 to 34 mm at f/2.88, with a half field of 47.675 to 32.16
degrees. The table gives 8 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d13 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.5 | infinity | 2.88 | 47.675 | 18.54847 | 3.49271 | 1.3 | 9.14416 | 39.81786 |
| 2 | 24 | infinity | 2.88 | 42.07 | 12.02987 | 3.02353 | 3.89859 | 7.61705 | 42.26538 |
| 3 | 28 | infinity | 2.88 | 37.58 | 6.96334 | 6.52852 | 6.19148 | 5.08422 | 45.44372 |
| 4 | 34 | infinity | 2.88 | 32.16 | 1 | 11.0959 | 7.83521 | 2 | 51.77562 |
| 5 | 19.596 | 359.4844 | not given | not given | 21.04149 | 0.99969 | 1.3 | 9.14416 | 39.81786 |
| 6 | 22.892 | 362.9532 | not given | not given | 14.47691 | 0.57649 | 3.89859 | 7.61705 | 42.26538 |
| 7 | 26.625 | 361.5763 | not given | not given | 9.43263 | 4.05923 | 6.19148 | 5.08422 | 45.44372 |
| 8 | 32.111 | 358.0809 | not given | not given | 3.54552 | 8.55038 | 7.83521 | 2 | 51.77563 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.2787 | 2.5 | 1.77279 / 49.5 | element 1, asphere |
| 2 | 18.5956 | 12.8205 | air |  |
| 3 | -83.4503 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 43.686 | 3.3554 | air |  |
| 5 | -313.6719 | 2.6689 | 1.75692 / 31.6 | element 3 |
| 6 | -98.062 | 0.2 | air |  |
| 7 | 37.0798 | 3.6299 | 1.75692 / 31.6 | element 4 |
| 8 | 78.4894 | d8 | air |  |
| 9 | 49.4652 | 1.2 | 1.71736 / 29.5 | element 5 |
| 10 | 24.3696 | 9.9505 | 1.5186 / 70 | element 6 |
| 11 | -57.419 | d11 | air |  |
| 12 | 39.569 | 2.8332 | 1.713 / 53.9 | element 7 |
| 13 | 126.0564 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -39.3369 | 1.2 | 1.7481 / 52.3 | element 8 |
| 16 | 25.958 | 3.2949 | 1.80518 / 25.4 | element 9 |
| 17 | 115.5584 | d17 | air |  |
| 18 | 55.1843 | 4.2195 | 1.65844 / 50.8 | element 10 |
| 19 | -54.8544 | 1.5 | air |  |
| 20 | 48.388 | 2 | 1.7847 / 26.1 | element 11 |
| 21 | 27.2065 | 2.0504 | air |  |
| 22 | 157.1203 | 2.7578 | 1.79668 / 45.4 | element 12 |
| 23 | -119.4629 | 0.2 | air |  |
| 24 | 319.2649 | 6.1314 | 1.6228 / 57 | element 13 |
| 25 | -19.7617 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | -51.3296 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.1617E-06 | 7.6785E-09 | -1.3588E-11 | 2.2624E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 34 | mm | 0.136 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the radii of surfaces 4 and 20 as -43.6860 and -48.3880, the thickness behind
  surface 21 as -2.0504 and one Abbe number as -26.1. Used here: all four with the plus sign, as in
  embodiments 1, 2, 4 and 5. With them all focal lengths and the near positions come out as printed.
- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
