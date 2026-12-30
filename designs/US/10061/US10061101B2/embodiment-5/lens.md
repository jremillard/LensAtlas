# Wide-angle lens, 6 elements, 0.73 mm, f/2.4

- lens: US10061101B2/embodiment-5
- source: US10061101B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.73
- f_number: 2.4
- half_field_deg: 82
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Ultra-wide-angle lens
assembly". It has 6 elements and 11 aspheric surfaces. The focal length is 0.73 mm at f/2.4, with a
half field of 82 degrees.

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
- Half field: 82.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 0.32 | 1.544 / 56.11 | element 1 |
| 2 | 0.5364 | 0.3633 | air | asphere |
| 3 | 1.3913 | 0.3 | 1.544 / 56.11 | element 2, asphere |
| 4 | 0.8886 | 0.1197 | air | asphere |
| 5 | 0.7869 | 0.577 | 1.636 / 23.78 | element 3, asphere |
| 6 | 2.5534 | 0.1397 | air | asphere |
| 7 | infinity | 0.03 | air | stop in the patent, stop |
| 8 | 1.3271 | 0.6345 | 1.544 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | -0.6207 | 0.04 | air | 8 in the patent, asphere |
| 10 | -0.6681 | 0.3 | 1.636 / 23.78 | 9 in the patent, element 5, asphere |
| 11 | -2.5775 | 0.03 | air | 10 in the patent, asphere |
| 12 | 0.8887 | 0.4858 | 1.544 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 4.9286 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.3 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.4624 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.3257 | -1.1127E-01 | -2.7183E-02 | -3.1997176E-02 | -4.7108E-02 | 3.9866E-02 |
| 3 | 0 | -1.574E-01 | 2.4791E-02 | 5.4032E-02 | -7.3181E-02 | -8.61889E-05 |
| 4 | -0.0992 | 4.5629E-01 | -5.2977E-01 | 3.7768E-01 | 1.5592E+00 | -5.74482E-06 |
| 5 | -0.1869 | 1.4911E-01 | -4.2125E-01 | 1.0204E+00 | 3.6913E-01 | 0 |
| 6 | -9.0667 | 3.8063E-01 | 2.529E+00 | -5.8053E+00 | -5.4092E-01 | 0 |
| 8 | 0.1786 | -7.5592E-02 | -1.6837E+00 | 6.3882E+00 | -3.394E+01 | 0 |
| 9 | -0.4239 | -9.8349E-01 | 1.9202E+00 | -7.9478E+00 | 2.3636E+01 | 0 |
| 10 | -0.147 | 1.423E-01 | -4.2351E+00 | 6.8686E+00 | 2.8707E+01 | 0 |
| 11 | -13.9321 | -3.2943E-01 | 2.8553E-01 | -3.7439E-01 | 2.2575E+00 | 0 |
| 12 | -8.3025 | 1.0809E-01 | -5.1206E-01 | 2.2963E-01 | -1.5614E-01 | 5.41045E-05 |
| 13 | 6.2475 | 2.9762E-01 | -8.4046E-01 | 5.4442E-01 | -1.9382E-01 | 3.6446E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.73 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | -0.98 | mm | 0.00784 | printed | lens table of Embodiment 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.7 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.57 | mm | 0.0126 | printed | lens table of Embodiment 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 0.87 | mm | 0.00696 | printed | lens table of Embodiment 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.9 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  1.58691), `f_element4` (calculated 0.878188). The patent means something else, or the number was
  misread.
