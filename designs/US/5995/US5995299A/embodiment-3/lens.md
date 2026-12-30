# Zoom lens, 7 elements, 36.61 to 68.39 mm, f/6 to 11.2

- lens: US5995299A/embodiment-3
- source: US5995299A
- example: Third embodiment, TABLE 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.61 to 68.39
- f_number: 6 to 11.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
7 elements and 3 aspheric surfaces. The focal length is 36.61 to 68.39 mm at f/6 to 11.2. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d9 | d15 |
|---|---|---|---|---|
| 1 | 36.61 | 6 | 4.2469 | 9.1236 |
| 2 | 68.39 | 11.2 | 1.701 | 29.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.712 | 2 | 1.50459 / 56.2 | element 1, asphere |
| 2 | 38.416 | 0.34 | air |  |
| 3 | -30.147 | 1.91 | 1.883 / 40.8 | element 2 |
| 4 | 5.101 | 0.04 | air | asphere |
| 5 | 5.168 | 2 | 1.497 / 81.61 | element 3 |
| 6 | -19.739 | 1.05 | air |  |
| 7 | -78.557 | 1.57 | 1.67741 / 28.52 | element 4 |
| 8 | -10.483 | 0.73 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | -29.24 | 1.85 | 1.67741 / 28.52 | element 5 |
| 11 | -11.661 | 1.54 | air | asphere |
| 12 | -7.247 | 1.1 | 1.883 / 40.8 | element 6 |
| 13 | -19.243 | 2.25 | air |  |
| 14 | -7.083 | 1.5 | 1.883 / 40.8 | element 7 |
| 15 | -13.195 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.12710643 | -7.032027462E-05 | -7.572450456E-07 | -3.300966383E-08 | 0 |
| 4 | -0.44487158 | 6.288996E-04 | 1.154155508E-05 | 4.808026727E-07 | -3.713177367179E-08 |
| 11 | 2.15033103 | -2.729760726E-04 | 3.538484186E-06 | -4.337401491E-07 | 7.246317682542E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.61 | mm | 0.146 | printed | Third embodiment, TABLE 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.1236 | mm | 0.21966 | printed | Third embodiment, TABLE 5 in text.md |
| f_2 | focal length | position 2 | 68.39 | mm | 0.274 | printed | Third embodiment, TABLE 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.04 | mm | 0.41034 | printed | Third embodiment, TABLE 5 in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 8 |  | 17.89 | mm | 0.143 | printed | TABLE 13 in text.md: f1/fw = 0.4886 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: calculated. The patent prints Ldw/fw and Ldw/LY in table 13; they give LY = 43.26 mm, the
  diagonal of 35 mm film. (The text calls LY the maximum image height.)
- The thicknesses from surface 9 on are printed one line too low in the table: 0.9000 stands at
  surface 9, the variable space at surface 10, and the last thickness, that of surface 14, is
  missing. Used here one line higher, with 1.50 mm at surface 14 (calculated). All printed focal
  lengths and back focal lengths then follow, and so does the focal length of the second group from
  table 13.
- Table 6 prints only two terms A10 for three surfaces. They are taken for surfaces 4 and 11; every
  other choice makes the lens worse.
- The flat surface in front of the variable space has no lens; it is probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
