# Zoom lens for a compact camera, 6 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-10
- source: US5541773A
- example: Example 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 28.15 to 13.88
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact 35 mm film camera. Two groups: the first is positive, the second negative;
zooming changes the one space between them. 6 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 28.15 | 15.6352 | 8.11 |
| 2 | 58.6 | 5.3 | 19.98 | 8.153 | 26.3 |
| 3 | 87.3 | 8 | 13.88 | 3.2397 | 52.97 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -577.2554 | 1.661 | 1.52540 / 56.25 | element 1, asphere |
| 2 | -299.4361 | 5.063 | air | asphere |
| 3 | -62.6196 | 1.68 | 1.74950 / 35.27 | element 2 |
| 4 | 45.3765 | 3.265 | 1.51633 / 64.15 | element 3 |
| 5 | -24.3885 | 0.65 | air |  |
| 6 | 78.4443 | 3.07 | 1.50378 / 66.81 | element 4 |
| 7 | -25.3373 | 1.149 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -38.3705 | 4.024 | 1.60342 / 38.01 | element 5 |
| 10 | -18.3614 | 4.474 | air |  |
| 11 | -12.8237 | 1.506 | 1.74100 / 52.68 | element 6, asphere |
| 12 | -393.7515 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.5417 | -2.4341E-04 | 8.2272E-08 | 6.586E-09 | 9.8647E-12 |
| 2 | -11.0283 | -2.0934E-04 | 6.6351E-07 | 1.0169E-09 | 3.9174E-11 |
| 11 | 0 | 2.6712E-05 | 3.3523E-08 | 1.1775E-09 | 6.3124E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.7074 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 1.0548 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 1.5714 | printed | lens table of Example 10 in text.md |
| bf_1 | back focal distance | position 1 | 8.11 | mm | 0.02 | printed | lens table of Example 10 in text.md |
| bf_2 | back focal distance | position 2 | 26.3 | mm | 0.026 | printed | lens table of Example 10 in text.md |
| bf_3 | back focal distance | position 3 | 52.97 | mm | 0.053 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -24.3373 for the radius of surface 7. One digit is wrong: with -25.3373 the
  three printed back focal distances follow within 0.004 mm, as printed they are off by 1.2 to 5.8
  mm.
- The focal lengths in the head of the table are the design values; the calculated ones are up to
  0.7 percent off, in most examples alike. The printed back focal distances follow to 0.02 mm, which
  proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
