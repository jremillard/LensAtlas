# Miniature camera lens, 6 elements, 3.98 mm, f/1.96

- lens: US10295793B2/embodiment-6
- source: US10295793B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 1.96
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., LTD from the patent "Camera lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.98 mm at f/1.96.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.56.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5345 | 0.5716 | 1.544 / 56.11 | element 1, asphere |
| 2 | 4.4655 | 0.0601 | air | asphere |
| 3 | 3.1223 | 0.225 | 1.651 / 21.52 | element 2, asphere |
| 4 | 2.2442 | 0.2865 | air | asphere |
| 5 | 7.7578 | 0.4492 | 1.535 / 55.8 | element 3, asphere |
| 6 | -25.1018 | 0.2061 | air | asphere |
| 7 | -3.1544 | 0.3031 | 1.651 / 21.52 | element 4, asphere |
| 8 | -3.6262 | 0.1739 | air | asphere |
| 9 | 16.236 | 0.3966 | 1.535 / 55.8 | element 5, asphere |
| 10 | -589.4029 | 0.2676 | air | asphere |
| 11 | 2.7403 | 0.7343 | 1.535 / 55.8 | element 6, asphere |
| 12 | 1.5074 | 0.6101 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.17 |  |
| 14 | infinity | 0.2358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0362 | 1.3915E-02 | 1.3383E-01 | -3.8897E-01 | 6.8212E-01 | -7.076E-01 | 3.9851E-01 | -1.0309E-01 |
| 2 | -6.0966 | -1.9368E-01 | 2.5283E-01 | -9.9102E-02 | -1.7073E-01 | 1.7783E-01 | -4.0815E-02 | -1.1598E-02 |
| 3 | -0.4078 | -2.9241E-01 | 3.8791E-01 | -1.1428E-01 | -1.3137E-01 | -7.8998E-02 | 3.245E-01 | -1.5942E-01 |
| 4 | 0.6635 | -1.5645E-01 | 3.5194E-01 | -7.1917E-01 | 1.8098E+00 | -2.9149E+00 | 2.4652E+00 | -7.9145E-01 |
| 5 | -0.7829 | -6.5854E-02 | 4.2746E-02 | -3.8462E-01 | 8.2152E-01 | -8.5687E-01 | 2.2821E-01 | 1.3639E-01 |
| 6 | -1.0001 | -9.0361E-02 | 1.4472E-01 | -2.8631E-01 | -2.6418E-02 | 4.4324E-01 | -4.3282E-01 | 1.4604E-01 |
| 7 | -0.1029 | -1.3211E-01 | 3.5833E-01 | -5.7432E-01 | 5.0424E-01 | -1.7823E-01 | -5.9054E-03 | 1.1077E-02 |
| 8 | -1.6741 | -2.9373E-02 | 6.8637E-02 | -2.9099E-01 | 4.8098E-01 | -3.2661E-01 | 1.002E-01 | -1.1627E-02 |
| 9 | 14.5392 | 3.5947E-01 | -6.6114E-01 | 6.7463E-01 | -5.1738E-01 | 2.6227E-01 | -7.66E-02 | 9.555E-03 |
| 10 | 0.2986 | 2.5653E-01 | -2.576E-01 | 1.1182E-01 | -2.6212E-02 | 2.5112E-03 | 9.0864E-05 | -2.411E-05 |
| 11 | -0.8399 | -2.2127E-01 | 5.7204E-02 | -1.1003E-03 | -2.1129E-03 | 4.3341E-04 | -3.6334E-05 | 1.1576E-06 |
| 12 | -1.0287 | -2.3461E-01 | 1.0952E-01 | -4.2758E-02 | 1.0677E-02 | -1.5378E-03 | 1.164E-04 | -3.579E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | 4.01 | mm | 0.0321 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -13.53 | mm | 0.108 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 11.09 | mm | 0.0887 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | -49.56 | mm | 0.396 | printed | lens table of Embodiment 6 in text.md |
| f_element5 | focal length of element 5 in air |  | 29.44 | mm | 0.236 | printed | lens table of Embodiment 6 in text.md |
| f_element6 | focal length of element 6 in air |  | -7.88 | mm | 0.063 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The image height is ImgH/f of the patent times f (0.895 x 3.98).
