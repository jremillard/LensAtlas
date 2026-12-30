# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-1-lens-table-9
- source: US7206143B2
- example: Example 1 of the second group of examples, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and six aspheric surfaces. The focal
length is 4.7 mm, with a half field of 34 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/2.8 for drawings.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 2.7407 | 0.912 | 1.51633 / 64.14 | element 1 |
| 3 | -8.6454 | 0.3395 | air |  |
| 4 | -4.3919 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 19.7384 | 0.5228 | air | asphere |
| 6 | -1.9837 | 0.8151 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -1.5571 | 0.2 | air | asphere |
| 8 | 1.8961 | 0.9033 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.6142 | 2.2572 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 3.7466 | -8.0644E-03 | 4.1382E-03 | -3.96E-03 |
| 5 | -1647.4094 | 1.393E-02 | 3.9433E-04 | -5.7048E-03 |
| 6 | 0 | 7.0783E-02 | 8.441E-03 | -4.2873E-03 |
| 7 | -1.0334 | 1.169E-02 | 3.3723E-03 | 2.49E-03 |
| 8 | -2.1492 | -3.3462E-02 | 3.8646E-03 | -1.2433E-04 |
| 9 | -3.3808 | -2.7513E-02 | 1.6517E-03 | -9.0825E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | paragraph 802 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.2572 | mm | 0.05 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The third space is printed as "d.sub.s = 0.3395"; it is d3.
- The patent has three groups of examples, each counted from 1. This is Example 1 of the group in
  paragraphs 799 to 844.
- Image height in the patent: 3.17 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
