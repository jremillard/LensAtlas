# Projection lens, 11 elements, 65 mm

- lens: US5900987A/table-2
- source: US5900987A
- example: Table 2 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 65
- f_number: 3
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by U.S. Precision Lens Inc from the patent "Zoom projection lenses for use with
pixelized panels". It has 11 elements and 4 aspheric surfaces. The focal length is 65 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 11.97.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.2623 | 12.2 | 1.607385 / 56.713892 | element 1 |
| 2 | -151.0216 | 0.85 | air |  |
| 3 | 72.4851 | 6.78 | 1.491756 / 57.44 | element 2, asphere |
| 4 | 78.8335 | 5.97 | air | asphere |
| 5 | 171.1424 | 5 | 1.491756 / 57.44 | element 3, asphere |
| 6 | 91.0328 | 7 | air |  |
| 7 | -38.034 | 2.64 | 1.806105 / 40.734353 | element 4 |
| 8 | 38.034 | 1.7 | air |  |
| 9 | 47.8102 | 5 | 1.846663 / 23.784819 | element 5 |
| 10 | 293.4792 | 39.546 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | -124.3987 | 2.7 | 1.784715 / 25.704276 | element 6 |
| 13 | -197.7516 | 4.7 | 1.487489 / 70.441164 | element 7 |
| 14 | -53.0339 | 0.2 | air |  |
| 15 | 41.2885 | 4.22 | 1.491756 / 57.44 | element 8 |
| 16 | 49.1002 | 40.32 | air | asphere |
| 17 | infinity | 25.27 | air |  |
| 18 | 1596.4179 | 3.5 | 1.846663 / 23.784819 | element 9 |
| 19 | 132.5951 | 12.22 | 1.487489 / 70.441164 | element 10 |
| 20 | -84.0672 | 0.2 | air |  |
| 21 | 134.8605 | 7.42 | 1.696802 / 55.459694 | element 11 |
| 22 | -302.4425 | 23.024 | air |  |
| 23 | infinity | 102.5 | 1.516798 / 64.198258 |  |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 3 | 1.508471 / 61.266087 |  |
| 26 | infinity | 9.999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.8472E-06 | 1.7951E-09 | 3.8227E-12 | -6.4936E-15 | -1.6112E-19 | -2.0328E-21 |
| 4 | -6 | -3.0348E-09 | 1.2372E-08 | -2.6347E-12 | 1.2805E-14 | -4.2741E-18 | -7.2023E-20 |
| 5 | 0 | 5.5142E-06 | 2.3098E-08 | -7.8388E-11 | 4.4028E-13 | -1.107E-15 | 1.1697E-18 |
| 16 | 0 | 1.5173E-06 | 1.487E-09 | -1.2077E-11 | 5.8468E-14 | -1.2585E-16 | 9.5929E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 64.9997 | mm | 0.26 | printed | the lens table of Table 2 |
| bf | paraxial focus from the last surface of the table |  | 9.999 | mm | 0.04 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05900987-2.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent gives the glasses only by name or code: surface 1 BACD2, surface 3 ACRYLIC, surface 5
  ACRYLIC, surface 7 NBFD13, surface 9 FDS90, surface 12 FD11, surface 13 FC5, surface 15 ACRYLIC,
  surface 18 FDS90, surface 19 FC5, surface 21 LAC14, surface 23 BSC7, surface 25 ZNC7. The indices
  and Abbe numbers of named glasses are those of the maker's catalog at the d line, from the glass
  files of ZemaxGlass, not from the patent.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 9.68359). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: calculated from the printed object height of 1900 and the printed magnification of 0.0063
  for the zoom position used here.
- Aperture: the text prints this F-number for the zoom position used here.
