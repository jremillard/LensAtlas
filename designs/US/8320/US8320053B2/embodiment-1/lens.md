# Zoom lens, 12 elements, 127.61 mm, f/3.95

- lens: US8320053B2/embodiment-1
- source: US8320053B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 127.61
- f_number: 3.95
- half_field_deg: 1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens". It has 12 elements and 3
aspheric surfaces. The focal length is 127.61 mm at f/3.95, with a half field of 1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.86817 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 38.16098 | 6.602 | 1.497 / 81.6 | element 2 |
| 3 | -1373.59827 | 0.15 | air |  |
| 4 | 38.33234 | 3.495 | 1.62041 / 60.3 | element 3 |
| 5 | 108.37417 | 0.15 | air |  |
| 6 | 26.32758 | 4.009 | 1.497 / 81.6 | element 4 |
| 7 | 73.36717 | 25.1 | air |  |
| 8 | 42.57972 | 0.8 | 1.883 / 40.8 | element 5 |
| 9 | 8.14724 | 2.61 | air |  |
| 10 | -26.06181 | 0.501 | 1.8042 / 46.5 | element 6 |
| 11 | 7.77862 | 1.535 | air |  |
| 12 | 10.12112 | 2.87 | 1.84666 / 23.8 | element 7 |
| 13 | -35.09253 | 0.501 | 1.883 / 40.8 | element 8 |
| 14 | 22.58731 | 1.7 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 8.64379 | 2.591 | 1.58913 / 61.3 | element 9, asphere |
| 17 | 100 | 0.15 | air | asphere |
| 18 | 11.20512 | 0.8 | 1.6727 / 32.2 | element 10 |
| 19 | 6.92804 | 14.78 | air |  |
| 20 | 29.3099 | 0.8 | 1.84666 / 23.8 | element 11 |
| 21 | 10.20742 | 0.15 | air |  |
| 22 | 7.6082 | 3.567 | 1.58913 / 61.3 | element 12, asphere |
| 23 | -13.01704 | 1.11 | air |  |
| 24 | infinity | 2.01 | 1.5168 / 64.2 |  |
| 25 | infinity | 3.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | 0 | 7.47648E-05 | -1.64583E-06 |
| 17 | 0 | 2.70888E-04 | -1.85763E-06 |
| 22 | -0.49373 | -1.76554E-04 | -2.1963E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 127.61 | mm | 0.51 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 3.54 | mm | 0.0638 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08320053-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 9: 8.14724 here, 8.14824 there; radius
  of surface 12: 10.1211 here, 10.1411 there.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
