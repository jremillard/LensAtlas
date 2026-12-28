# Projection lens, 10 elements, 41.138 mm

- lens: US5900987A/table-4
- source: US5900987A
- example: Table 4 in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.138
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by U.S. Precision Lens Inc from the patent "Zoom projection lenses for use with
pixelized panels". It has 10 elements and 6 aspheric surfaces. The focal length is 41.138 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.1192 | 4 | 1.491756 / 57.44 | element 1, asphere |
| 2 | 28.6752 | 21.75889 | air | asphere |
| 3 | 256.8968 | 3 | 1.7725 / 49.624284 | element 2 |
| 4 | 47.0695 | 8.52922 | air |  |
| 5 | 48.37 | 16.6 | 1.60342 / 38.03 | element 3 |
| 6 | -32.643 | 3 | 1.7725 / 49.624284 | element 4 |
| 7 | infinity | 19.07 | air |  |
| 8 | infinity | 28 | air | stop |
| 9 | 96.1698 | 5.8 | 1.590481 / 30.87 | element 5, asphere |
| 10 | 117.8798 | 1.4 | air | asphere |
| 11 | 130.201 | 6.5 | 1.567324 / 42.843119 | element 6 |
| 12 | -476.3686 | 36.86854 | air |  |
| 13 | -128.7857 | 4 | 1.805184 / 25.465194 | element 7 |
| 14 | 179.5482 | 8 | 1.487489 / 70.441164 | element 8 |
| 15 | -168.9204 | 0.5 | air |  |
| 16 | 69.83 | 16.5 | 1.487489 / 70.441164 | element 9 |
| 17 | -62.5511 | 0.5 | air |  |
| 18 | -87.8192 | 7 | 1.491756 / 57.44 | element 10, asphere |
| 19 | -103.0259 | 33.25 | air | asphere |
| 20 | infinity | 102.5 | 1.516798 / 64.198258 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 3 | 1.508471 / 61.266087 |  |
| 23 | infinity | 9.96847 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.4998E-06 | -3.5353E-09 | 3.7569E-12 | -1.0504E-15 | -3.0877E-18 | 2.432E-21 |
| 2 | 0 | -2.3321E-06 | -4.6694E-09 | -1.0033E-11 | 1.7968E-14 | -3.6978E-17 | 1.7499E-20 |
| 9 | 0 | 9.4305E-07 | -1.4481E-09 | -1.3315E-12 | 1.7778E-15 | -1.2101E-18 | -5.2403E-21 |
| 10 | 0 | 1.3499E-06 | -1.7169E-09 | -6.5111E-13 | 5.5571E-16 | 1.7201E-18 | -8.3075E-21 |
| 18 | 0 | 1.2783E-07 | 1.0188E-10 | 6.5284E-14 | -2.7744E-16 | -3.2526E-19 | -1.5926E-22 |
| 19 | 0 | 1.9315E-06 | 3.8346E-10 | 2.332E-13 | -1.0526E-16 | -6.0027E-19 | -1.6353E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.1379 | mm | 0.165 | printed | the lens table of Table 4 |
| bf | paraxial focus from the last surface of the table |  | 9.96847 | mm | 0.0399 | printed | the lens table of Table 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05900987-4.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent gives the glasses only by name or code: surface 1 ACRYLIC, surface 3 TAF1, surface 5
  F5, surface 6 TAF1, surface 9 STYRENE, surface 11 FL6, surface 13 FD6, surface 14 FC5, surface 16
  FC5, surface 18 ACRYLIC, surface 20 BSC7, surface 22 ZNC7. The indices and Abbe numbers of named
  glasses are those of the maker's catalog at the d line, from the glass files of ZemaxGlass, not
  from the patent.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 10.0394). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
