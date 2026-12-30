# Petzval lens for visible light and infrared, 134 mm F/3.2057

- lens: US5781336A/petzval-table-2
- source: US5781336A
- example: Table 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.35
- f_number: 3.2057
- half_field_deg: 4.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that is sharp for visible light and for infrared up to 5.9 micrometers at the same time, by
Lockheed Martin, for reconnaissance and night vision. Two pairs far apart and a small lens in front
of the picture that flattens it. All lenses are crystals: magnesium oxide and calcium fluoride. From
the patent "Method and system for multi-spectral imaging in the visible and infrared spectrums".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are named. There is no index in the table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 3.2057 (focal length divided by entrance pupil diameter).
- Half field: 4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.85 | 3.72364 | MgO |  |
| 2 | 42.9006 | 9.31164 | CaF2 |  |
| 3 | -653.0086 | 25.10155 | air |  |
| 4 | infinity | 52.6542 | air | stop |
| 5 | 108.9406 | 3.72364 | MgO |  |
| 6 | 49.82718 | 11.17473 | CaF2 |  |
| 7 | -74.295 | 64.2366 | air |  |
| 8 | -30.37078 | 1.86182 | CaF2 | asphere |
| 9 | infinity | 4.541152 | air |  |

Materials are crystals: MgO is magnesium oxide, CaF2 calcium fluoride.

| surface | K |
|---|---|
| 8 | -5.7132 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 587.6 nm | 134.351 | mm | 0.54 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- The materials are named, not described by numbers. The patent prints 1.7405 to 1.6240 for
  magnesium oxide and 1.4348 to 1.39460 for calcium fluoride between 0.55 and 5.35 micrometers. This
  agrees with the usual formulas (Stephens and Malitson 1952 for MgO, Malitson 1963 for CaF2).
- The wavelength of the printed focal length is not given. The focal length of the table changes a
  little between visible light and infrared.
- The table was read by an AI from the text of the patent and traced before it was taken.
