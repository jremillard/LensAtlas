# Miniature camera lens, 5 elements, 3.423 mm, f/2

- lens: US10642001B2/embodiment-2
- source: US10642001B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.423
- f_number: 2
- half_field_deg: 39.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.423 mm at f/2, with a half
field of 39.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.24 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.38025 | 0.576 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 9.88765 | 0.062 | air | asphere |
| 3 | -8.69315 | 0.238 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 22.97631 | 0.348 | air | asphere |
| 5 | 9.33632 | 0.237 | 1.6614 / 20.41 | element 3, asphere |
| 6 | 4.71713 | 0.16 | air | asphere |
| 7 | -5.95228 | 0.765 | 1.5439 / 55.95 | element 4, asphere |
| 8 | -1.28295 | 0.504 | air | asphere |
| 9 | 142.1579 | 0.349 | 1.5439 / 55.95 | element 5, asphere |
| 10 | 1.38044 | 0.4 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.368 | 1.3885E-01 | -2.5881E-02 | -1.18E-01 | 3.8379E-01 | -5.9448E-01 | 4.6382E-01 | -1.8914E-01 |
| 2 | 0 | -7.7317E-02 | 1.8102E-01 | -2.1696E-01 | 1.5966E-01 | -8.2505E-01 | 1.3122E+00 | -6.2972E-01 |
| 3 | 0 | -2.4456E-02 | 4.7726E-01 | -1.0726E+00 | 1.3494E+00 | -1.2807E+00 | 1.0093E+00 | -3.7974E-01 |
| 4 | 468.71 | -3.3206E-02 | 3.3874E-01 | -7.878E-01 | 1.5975E+00 | -2.6813E+00 | 2.5369E+00 | -9.6437E-01 |
| 5 | 33.257 | -4.1515E-01 | 1.6321E-01 | -1.3325E-01 | -3.4567E-01 | 7.5171E-01 | -1.5332E-01 | -2.2558E-01 |
| 6 | -43.425 | -2.9894E-01 | 1.0255E-01 | 1.3203E-01 | -2.666E-01 | 2.6501E-01 | 6.9981E-02 | -1.0078E-01 |
| 7 | 17.721 | -4.2223E-02 | -2.3608E-02 | 2.7387E-01 | -3.0844E-01 | 2.0078E-01 | -8.773E-02 | 1.7714E-02 |
| 8 | -1.6154 | 2.4468E-02 | -6.2459E-02 | 1.5178E-01 | -9.3807E-02 | 2.4188E-02 | -2.8131E-03 | 1.0409E-04 |
| 9 | 0 | -4.2346E-01 | 4.7225E-01 | -3.2813E-01 | 1.4082E-01 | -3.4906E-02 | 4.5774E-03 | -2.4609E-04 |
| 10 | -8.9495 | -1.7852E-01 | 1.4456E-01 | -7.7699E-02 | 2.5552E-02 | -5.0316E-03 | 5.4284E-04 | -2.4229E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.423 | mm | 0.0137 | printed | text.md |
| f_element2 | focal length of element 2 in air |  | -9.546 | mm | 0.0764 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -16.502 | mm | 0.132 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -2.579 | mm | 0.0206 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -14.7159). The patent means something else, or the number was misread.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
