# Wide-angle lens, 6 elements, 0.67 mm, f/2.4

- lens: US10061101B2/embodiment-1
- source: US10061101B2
- example: Embodiment 1, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.67
- f_number: 2.4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Ultra-wide-angle lens
assembly". It has 6 elements and 11 aspheric surfaces. The focal length is 0.67 mm at f/2.4, with a
half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3574 | 1.59 / 61.1 | element 1 |
| 2 | 0.5157 | 0.4135 | air | asphere |
| 3 | 1.2255 | 0.3 | 1.544 / 56.11 | element 2, asphere |
| 4 | 0.9551 | 0.1224 | air | asphere |
| 5 | 0.8798 | 0.6396 | 1.635 / 23.78 | element 3, asphere |
| 6 | 4.4368 | 0.2213 | air | asphere |
| 7 | infinity | 0.03 | air | stop in the patent, stop |
| 8 | 1.489 | 0.5707 | 1.544 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | -0.6397 | 0.04 | air | 8 in the patent, asphere |
| 10 | -0.6707 | 0.3 | 1.635 / 23.78 | 9 in the patent, element 5, asphere |
| 11 | -2.4218 | 0.0507 | air | 10 in the patent, asphere |
| 12 | 0.9891 | 0.4866 | 1.544 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 14.409 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.3 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.4595 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.3504 | -9.9172E-02 | 2.8514E-02 | -2.9021E-02 | -4.2702E-02 | 3.9042E-02 | 9.8351E-13 |
| 3 | 0 | -1.3628E-01 | -1.1357E-02 | -5.7836E-02 | 1.6253E-02 | -8.6189E-05 | 0 |
| 4 | -0.5881 | 4.0363E-01 | -7.0194E-01 | 1.1299E-01 | 7.8625E-02 | -5.7448E-06 | 0 |
| 5 | -0.207 | 2.5415E-02 | -2.4421E-01 | -1.0293E-01 | 6.9314E-01 | 0 | 0 |
| 6 | 0 | 3.3253E-01 | 1.6177E+00 | -4.1023E+00 | 1.8028E+01 | 0 | 0 |
| 8 | 2.1806 | 6.9218E-02 | -2.6313E+00 | 2.3728E+01 | -8.4116E+01 | 0 | 0 |
| 9 | -0.3297 | -7.9747E-01 | 1.2212E+00 | -4.5922E+00 | 2.6859E+01 | 0 | 0 |
| 10 | -0.0157 | -2.7167E-02 | -3.5808E+00 | 6.9215E+00 | 2.8714E+01 | 0 | 0 |
| 11 | -4.6372 | -3.8647E-01 | 3.8917E-01 | -4.3885E-02 | 1.6352E+00 | 0 | 0 |
| 12 | -9.0932 | 6.0865E-02 | -4.0903E-01 | 2.457723E-01 | -3.8667E-02 | 5.41045E-05 | 0 |
| 13 | 0 | 4.027E-01 | -8.1912E-01 | 5.8324E-01 | -1.8875E-01 | 3.6446E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.67 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -0.88 | mm | 0.00704 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -13.03 | mm | 0.104 | printed | lens table of Embodiment 1 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 0.91 | mm | 0.00728 | printed | lens table of Embodiment 1 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.55 | mm | 0.0124 | printed | lens table of Embodiment 1 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.92 | mm | 0.0154 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element5` (calculated
  -1.56489). The patent means something else, or the number was misread.
