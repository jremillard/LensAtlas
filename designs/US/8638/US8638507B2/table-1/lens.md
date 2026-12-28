# Fisheye lens, 8 elements, 1.68 mm, f/1.55

- lens: US8638507B2/table-1
- source: US8638507B2
- example: Table 1 in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 1.55
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens by Samsung Techwin Co., Ltd. from the patent "Fisheye lens system and photographing
apparatus". It has 8 elements and one aspheric surface. The focal length is 1.68 mm at f/1.55, with
a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.9444 | 1 | 1.743299 / 49.22 | element 1 |
| 2 | 4.75 | 2.812 | air |  |
| 3 | 289.0614 | 0.8 | 1.744001 / 44.899 | element 2 |
| 4 | 4.8652 | 1.4782 | air |  |
| 5 | -18.2821 | 0.8 | 1.677902 / 55.518 | element 3 |
| 6 | 7.7897 | 1.8876 | air |  |
| 7 | 23.7713 | 1.4 | 1.805184 / 25.046 | element 4 |
| 8 | -10.5745 | 5.5064 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.9602 | 1.5 | 1.487489 / 70.44 | element 5 |
| 11 | -14.8669 | 0.7928 | air |  |
| 12 | 22.3286 | 2.2 | 1.620409 / 60.34 | element 6 |
| 13 | -3.6 | 0.7 | 1.755199 / 27.53 | element 7 |
| 14 | -189.1332 | 0.7378 | air |  |
| 15 | 12.3953 | 1.8 | 1.48463 / 69.8 | element 8, asphere |
| 16 | -5.1469 | 0.1 | air |  |
| 17 | infinity | 2.25 | 1.516798 / 64.198 |  |
| 18 | infinity | 3.1681 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 15 | 0.0437 | -3.1E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08638507-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The formula for the aspheric surfaces is a picture, so the text does not show it. The conic
  constant is read the usual way, 0 for a sphere.
