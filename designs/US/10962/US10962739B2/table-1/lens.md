# Wide-angle lens, 4 elements, 2.14 mm, f/2.25

- lens: US10962739B2/table-1
- source: US10962739B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.25
- half_field_deg: 50.23
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Camera lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.14 mm at f/2.25, with a half field of
50.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.516 | 0.6133 | 1.64 / 23.5 | element 1, asphere |
| 2 | 3.1543 | 0.3155 | air | asphere |
| 3 | infinity | 0.1904 | air | stop in the patent, stop |
| 4 | -6.0469 | 0.685 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -1.0999 | 0.1426 | air | 4 in the patent, asphere |
| 6 | -0.6725 | 0.6325 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.8812 | 0.03 | air | 6 in the patent, asphere |
| 8 | 1.2316 | 0.7442 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 1.1563 | 0.7308 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.3 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.2456 | 2.9247E-02 | 1.5296E-02 | -2.4691E-02 | 1.9903E-02 | -1.4463E-04 | -5.9714E-03 | 2.284E-03 |
| 2 | 5 | 1.1008E-01 | -1.4043E-01 | 9.9462E-02 | 2.7193E-01 | -7.8784E-01 | 7.8026E-01 | -2.8649E-01 |
| 4 | -45.1459 | -2.133E-01 | -2.3131E-01 | -4.4516E-01 | 3.0224E-01 | 5.0344E-12 | 5.7851E-13 | -5.3988E-13 |
| 5 | -0.0968 | -4.8956E-02 | 3.2558E-01 | -3.6404E-01 | 5.8302E-02 | 4.8752E-02 | 1.8133E-09 | 3.081E-10 |
| 6 | -1.4809 | 1.2505E-01 | -1.3994E-01 | 3.2332E-01 | -1.6067E-01 | -1.1485E-03 | 1.9611E-03 | 6.5385E-03 |
| 7 | -0.9983 | -3.8901E-02 | 4.7375E-02 | -9.1492E-02 | 5.0488E-02 | 9.3052E-04 | 8.3495E-05 | 6.9163E-05 |
| 8 | -0.6818 | -2.0272E-01 | 6.4779E-02 | -2.849E-02 | 6.9829E-03 | -6.7768E-04 | 1.3197E-05 | -2.2037E-06 |
| 9 | -0.7823 | -2.0575E-01 | 8.1546E-02 | -3.5375E-02 | 1.0383E-02 | -1.9585E-03 | 2.0925E-04 | -9.5339E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.11871). The
  patent means something else, or the number was misread.
- The patent prints the F-number of this embodiment as 2.2.5. That is a misprint for 2.25, the value
  of the other embodiments.
