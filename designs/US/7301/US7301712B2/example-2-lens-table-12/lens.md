# Telephoto lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-2-lens-table-12
- source: US7301712B2
- example: Example 2 lens table 12, in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: not given
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Image-formation optical system, and imaging
system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length is 3.3
mm, with a half field of 5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 5.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -4.4414 | 1.0851 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7656 | 0.1025 | air | asphere |
| 4 | 7.3594 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8221 | 0.8483 | air | asphere |
| 6 | 3.51 | 1.1893 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -5.2488 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.1653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.6276 | -1.8738E-01 | 1.9184E-01 | -8.9468E-01 | 7.504E-01 |
| 3 | -3.0386 | -1.7124E-01 | -1.4963E-03 | 2.4987E-02 | -4.2838E-02 |
| 4 | 0 | 5.9413E-03 | 1.5563E-02 | -3.3203E-03 | 1.6576E-04 |
| 5 | -4.8199 | 1.538E-02 | 2.1836E-02 | -1.2885E-02 | 3.1166E-03 |
| 6 | 0 | -4.6658E-02 | 2.1561E-02 | -4.3006E-03 | 1.7143E-04 |
| 7 | -57.2784 | -3.2297E-02 | 1.4832E-02 | -1.5028E-03 | -1.6629E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | lens table of Example 2 lens table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
