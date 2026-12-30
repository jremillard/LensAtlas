# Optical disc lens or collimator, 5 elements, 6.45 mm, f/3.01

- lens: US8804254B2/embodiment-6
- source: US8804254B2
- example: Embodiment 6, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.45
- f_number: 3.01
- half_field_deg: 37.51
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has
5 elements and 10 aspheric surfaces. The focal length is 6.45 mm at f/3.01, with a half field of
37.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2686 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.8381 | 2.0814 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -3.2198 | 0.4228 | air | asphere |
| 3 | 5.5559 | 0.7547 | 1.634 / 23.9 | element 2, asphere |
| 4 | 2.3033 | 0.3485 | air | asphere |
| 5 | 6.5145 | 0.7682 | 1.5346 / 56.16 | element 3, asphere |
| 6 | -10.3933 | 1.7623 | air | asphere |
| 7 | -2.7768 | 0.6682 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -1.7258 | 0.2189 | air | asphere |
| 9 | 7.4922 | 1.401 | 1.5346 / 56.16 | element 5, asphere |
| 10 | 1.9993 | 0.62 | air | asphere |
| 11 | infinity | 0.3 | 1.5167 / 64.19 |  |
| 12 | infinity | 1.0383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.116E-03 | 1.998E-04 | -4.002E-05 | 4.143E-06 | 0 | 0 |
| 2 | -5.458 | 9.844E-03 | -7.737E-03 | 3.355E-03 | -8.438E-04 | 9.244E-05 | 0 |
| 3 | -8.922 | 1.146E-02 | -5.176E-03 | 1.341E-03 | -1.95E-04 | 0 | 0 |
| 4 | -1.546 | -2.734E-02 | 1.276E-02 | -4.772E-03 | 1.143E-03 | -1.348E-04 | 0 |
| 5 | 0 | -6.495E-03 | 2.34E-03 | -4.2E-05 | 7.978E-05 | -2.073E-05 | 0 |
| 6 | 0 | -6.994E-06 | -5.544E-04 | -4.243E-04 | 1.825E-04 | -8.508E-06 | 0 |
| 7 | 0.1675 | 3.094E-02 | -1.255E-03 | -1.434E-04 | 3.981E-05 | -3.985E-06 | 0 |
| 8 | -2.579 | 2.389E-03 | 1.41E-03 | 4.826E-05 | -4.132E-05 | 1.461E-06 | 1.361E-07 |
| 9 | -3.456 | -1.749E-02 | 1.277E-03 | -3.048E-05 | 0 | 0 | 0 |
| 10 | -6.371 | -8.844E-03 | 6.623E-04 | -4.574E-05 | 1.45E-06 | -1.616E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4496 | mm | 0.0258 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 6.698 | mm | 0.0536 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.743 | mm | 0.0539 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 7.579 | mm | 0.0606 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 6.95 | mm | 0.0556 | printed | lens table of Embodiment 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.577 | mm | 0.0446 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -6.81957). The patent means something else, or the number was misread.
