# Camera lens, 20 elements, 360 mm, f/11

- lens: US3743384A/example-1
- source: US3743384A
- example: Example 1 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 360
- f_number: 11
- half_field_deg: 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "OPTICAL SYSTEM FOR THE MAGNIFICATION VARYING
PORTION OF AN ULTRA-TELEPHOTO TYPE ZOOM LENS". It has 20 elements with spherical surfaces only. The
focal length is 360 mm at f/11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 141.138 behind surface 21, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 441.5 | 8 | 1.48606 / 81.5 | element 1 |
| 2 | -580 | 0.2 | air |  |
| 3 | 274.2 | 9.5 | 1.48606 / 81.5 | element 2 |
| 4 | -638.1 | 1 | air |  |
| 5 | -638.1 | 4 | 1.744 / 44.9 | element 3 |
| 6 | 298.2 | 6 | 1.58913 / 61.2 | element 4 |
| 7 | 1281.5 | 11.258 | air |  |
| 8 | 8939.7 | 4.7 | 1.7552 / 27.5 | element 5 |
| 9 | -126.6 | 2.6 | 1.58913 / 61.2 | element 6 |
| 10 | 172.9 | 6 | air |  |
| 11 | -166.7 | 1.3 | 1.48606 / 81.5 | element 7 |
| 12 | 118.3 | 3 | 1.58875 / 51.2 | element 8 |
| 13 | 238.7 | 6 | air |  |
| 14 | -149.8 | 2.6 | 1.5168 / 64.2 | element 9 |
| 15 | 444.7 | 64.853 | air |  |
| 16 | -3106.9 | 3.5 | 1.62041 / 60.3 | element 10 |
| 17 | -134.2 | 2.6 | 1.61293 / 36.9 | element 11 |
| 18 | -203.7 | 0.2 | air |  |
| 19 | 398.1 | 4.7 | 1.48606 / 81.5 | element 12 |
| 20 | -143.2 | 2.6 | 1.7552 / 27.5 | element 13 |
| 21 | -246.4 | 143.138 | air |  |
| 22 | 344.6 | 4 | 1.51454 / 54.6 | element 14 |
| 23 | -577.7 | 6.2 | air |  |
| 24 | 85.8 | 6 | 1.48606 / 81.5 | element 15 |
| 25 | -1535 | 13.5 | 1.744 / 44.9 | element 16 |
| 26 | 80 | 6.3 | 1.6393 / 45 | element 17 |
| 27 | 136.359 | 139.4 | air |  |
| 28 | 385.1 | 2.7 | 1.50137 / 56.5 | element 18 |
| 29 | -385.1 | 15.2 | air |  |
| 30 | -124.9 | 2.8 | 1.74443 / 49.4 | element 19 |
| 31 | 87.5 | 4.4 | 1.60342 / 38 | element 20 |
| 32 | -200.4 | 235.2012 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 360 | mm | 1.44 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003743384_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 29, 32 with the other sign. With the sign used here, which
  is that of the Zemax file, the printed focal length follows.
- Field: the plots of the patent are labelled up to 3.4 degrees at the shortest focal length, which
  is the one of this table.
