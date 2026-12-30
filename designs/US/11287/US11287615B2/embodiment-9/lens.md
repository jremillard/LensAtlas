# Camera lens, 5 elements, 10.58 mm, f/2.93

- lens: US11287615B2/embodiment-9
- source: US11287615B2
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.58
- f_number: 2.93
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens set". It has 5
elements and 10 aspheric surfaces. The focal length is 10.58 mm at f/2.93.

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
- Field: image heights up to 2.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8504 | 1.3 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.674 | 0.3662 | air | asphere |
| 3 | infinity | 0.006 | air | stop in the patent, stop |
| 4 | 22.9126 | 0.3 | 1.65 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | 3.8586 | 0.7094 | air | 4 in the patent, asphere |
| 6 | 2.7523 | 1.2942 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -29.4584 | 0.6646 | air | 6 in the patent, asphere |
| 8 | 300 | 0.8107 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -24.2857 | 0.8148 | air | 8 in the patent, asphere |
| 10 | -126.216 | 0.4126 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | 4.0739 | 1.1398 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 3.0005 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2034 | -1.0598E-03 | -4.8789E-04 | 1.8785E-04 | -2.9895E-05 | 2.1494E-05 | -7.1572E-06 | 1.134E-06 |
| 2 | 1.079 | -5.7556E-04 | -1.2216E-02 | 4.2673E-03 | 1.314E-03 | -8.941E-04 | 8.8556E-05 | 1.3786E-05 |
| 4 | -84.1342 | 1.4271E-02 | -4.4193E-02 | 4.2263E-02 | -1.8582E-02 | 3.8377E-03 | -3.2878E-04 | 1.1827E-06 |
| 5 | -12.0913 | 2.7446E-02 | -4.6342E-02 | 5.1172E-02 | -2.6083E-02 | 6.6358E-03 | -8.6532E-04 | 4.6228E-05 |
| 6 | -5.2105 | 9.6073E-03 | -1.0274E-02 | 7.2818E-03 | -2.2513E-03 | 4.7795E-04 | -5.8269E-05 | 3.1397E-06 |
| 7 | 99 | -1.3406E-02 | -3.4463E-03 | 3.255E-03 | -6.0148E-04 | 7.1444E-05 | 1.2569E-05 | -2.6437E-07 |
| 8 | -99 | 1.693E-02 | 2.951E-03 | -2.0922E-03 | 3.9233E-04 | -1.3661E-05 | 2.4798E-05 | -7.9001E-06 |
| 9 | 99 | 1.4943E-02 | 1.5614E-02 | -7.6088E-03 | 1.7442E-03 | -3.925E-04 | 1.5175E-04 | -2.5302E-05 |
| 10 | 99 | -1.5447E-01 | 8.394E-02 | -3.1478E-02 | 4.2029E-03 | 2.3674E-03 | -1.1252E-03 | 1.5261E-04 |
| 11 | -10.5677 | -1.2779E-01 | 8.848E-02 | -4.8767E-02 | 2.0064E-02 | -5.4647E-03 | 8.7618E-04 | -6.1886E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.58 | mm | 0.0423 | printed | lens table of Embodiment 9 in text.md |
| f_element1 | focal length of element 1 in air |  | 14.91 | mm | 0.119 | printed | lens table of Embodiment 9 in text.md |
| f_element2 | focal length of element 2 in air |  | -7.29 | mm | 0.0583 | printed | lens table of Embodiment 9 in text.md |
| f_element3 | focal length of element 3 in air |  | 4.67 | mm | 0.0374 | printed | lens table of Embodiment 9 in text.md |
| f_element4 | focal length of element 4 in air |  | 36.36 | mm | 0.291 | printed | lens table of Embodiment 9 in text.md |
| f_element5 | focal length of element 5 in air |  | -7.2 | mm | 0.0576 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 10.4994),
  `f_element2` (calculated -7.18301), `f_element4` (calculated 34.5986). The patent means something
  else, or the number was misread.
- Aperture: the F-number is calculated from the printed f1/EPD = 4.13 and f1 = 14.91 mm.
