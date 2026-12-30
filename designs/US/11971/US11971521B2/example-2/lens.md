# Miniature camera lens, 4 elements, 1.73 mm

- lens: US11971521B2/example-2
- source: US11971521B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.73
- f_number: not given
- half_field_deg: 42.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.73 mm, with a half field of 42.8
degrees.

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
- Half field: 42.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0787 | air | 0 in the patent, stop |
| 2 | 1.4467 | 0.256 | 1.53 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 1.1704 | 0.1109 | air | 2 in the patent, asphere |
| 4 | 1.172 | 0.3919 | 1.63 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.7221 | 0.2402 | air | 4 in the patent, asphere |
| 6 | -1.633 | 0.497 | 1.53 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | -7.6934 | 0.0808 | air | 6 in the patent, asphere |
| 8 | 0.5484 | 0.3293 | 1.63 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 0.8389 | 0.3734 | air | 8 in the patent, asphere |
| 10 | infinity | 0.25 | 1.51 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4706 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -18.0958 | 8.8973E-02 | 3.3823E+00 | -4.2023E+01 | 2.2248E+02 | -6.2982E+02 | 9.1699E+02 | -4.6514E+02 |
| 3 | -19.4214 | 1.0816E+00 | -1.5076E+01 | 1.0988E+02 | -5.4361E+02 | 1.74E+03 | -3.5475E+03 | 4.4529E+03 |
| 4 | -18.8167 | 1.0271E+00 | -5.403E+00 | 1.383E+01 | -7.2276E+00 | -1.2149E+02 | 4.7187E+02 | -7.8004E+02 |
| 5 | -13.0704 | 3.2622E-01 | -1.7941E+00 | 1.2224E+01 | -6.3513E+01 | 1.7715E+02 | -2.841E+02 | 2.6477E+02 |
| 6 | -15.2799 | 4.7392E-02 | -1.5238E+00 | 9.2779E+00 | -3.1326E+01 | 5.8191E+01 | -5.6641E+01 | 2.3441E+01 |
| 7 | 39.0814 | -3.2521E+00 | 1.7751E+01 | -7.0297E+01 | 1.9471E+02 | -3.6844E+02 | 4.6351E+02 | -3.6804E+02 |
| 8 | -6.4917 | 4.5335E-01 | -1.8604E+00 | 2.349E+00 | 2.6889E+00 | -1.4724E+01 | 2.3481E+01 | -1.9072E+01 |
| 9 | -1.4574 | 2.5559E-02 | -1.9441E+00 | 5.9218E+00 | -1.0039E+01 | 1.0418E+01 | -6.6941E+00 | 2.5688E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.1024E+02 | 3.335E+02 |
| 3 | -3.1405E+03 | 9.5351E+02 |
| 4 | 6.1325E+02 | -1.8487E+02 |
| 5 | -1.3368E+02 | 2.8423E+01 |
| 6 | 1.8559E+00 | -3.2566E+00 |
| 7 | 1.6644E+02 | -3.2571E+01 |
| 8 | 7.9482E+00 | -1.3461E+00 |
| 9 | -5.3178E-01 | 4.4758E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.73 | mm | 0.00692 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -17.12 | mm | 0.137 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.36 | mm | 0.0189 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -4.05 | mm | 0.0324 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.74 | mm | 0.0139 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.74606). The
  patent means something else, or the number was misread.
