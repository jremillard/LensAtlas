# Miniature camera lens, 6 elements, 4.098 mm, f/1.75

- lens: US11372212B2/embodiment-2
- source: US11372212B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.098
- f_number: 1.75
- half_field_deg: 44.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +-+-+- refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.098 mm at f/1.75, with a half field of 44.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.105 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.793 | 0.303 | 1.5467 / 55.82 | element 1, asphere |
| 2 | -6.952 | 0.031 | air | asphere |
| 3 | 2.689 | 0.428 | 1.6781 / 19.39 | element 2, asphere |
| 4 | 2.025 | 0.231 | air | asphere |
| 5 | -390.879 | 0.604 | 1.5467 / 55.82 | element 3, asphere |
| 6 | -3.6 | 0.617 | air | asphere |
| 7 | 4.001 | 0.256 | 1.6516 / 22.54 | element 4, asphere |
| 8 | 2.635 | 0.276 | air | asphere |
| 9 | 7.39 | 0.826 | 1.5467 / 55.82 | element 5, asphere |
| 10 | -2.683 | 0.583 | air | asphere |
| 11 | 3.207 | 0.426 | 1.5461 / 56.03 | element 6, asphere |
| 12 | 1.104 | 0.637 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 45.893 | 0.21591 | -0.39224 | -0.57347 | 3.9976 | -6.5152 | 4.3808 | -0.80649 | 1.3194 | -1.4092 |
| 2 | -222.79 | -0.0731 | 0.43223 | -2.3457 | 8.0157 | -16.187 | 21.325 | -17.16 | 6.9489 | -0.6788 |
| 3 | 3.0909 | -0.29038 | 0.2806 | -2.4179 | 9.3505 | -21.591 | 31.281 | -27.814 | 13.555 | -2.7413 |
| 4 | 1.3086 | -0.24449 | 0.10374 | -1.0763 | 4.1236 | -9.36 | 12.569 | -9.7165 | 4.0002 | -0.69503 |
| 5 | 249.69 | -0.010748 | -0.11385 | 1.3146 | -7.0039 | 19.129 | -31.514 | 31.586 | -17.393 | 3.9785 |
| 6 | -27.609 | -0.49686 | 1.1013 | -0.72141 | -10.845 | 46.913 | -94.175 | 105.11 | -62.587 | 15.486 |
| 7 | -11.803 | -0.57534 | 1.6971 | -5.5801 | 13.204 | -23.02 | 30.23 | -27.213 | 14.251 | -3.2213 |
| 8 | -2.3746 | -1.302 | 1.4113 | 4.1005 | -32.001 | 87.061 | -117.4 | 80.036 | -23.895 | 1.5636 |
| 9 | -1.5764 | 0.86725 | -10.676 | 65.264 | -260.42 | 638.74 | -968.22 | 894.86 | -465.87 | 105.04 |
| 10 | -0.27373 | 2.7341 | -14.195 | 81.87 | -317 | 793.98 | -1267.3 | 1243.7 | -683.11 | 160.18 |
| 11 | -95.987 | -17.326 | 47.963 | -90.135 | 297.03 | -866.99 | 1486.3 | -1453.3 | 764.01 | -168.71 |
| 12 | -5.9923 | -11.142 | 52.474 | -217.33 | 686.4 | -1497.6 | 2138.1 | -1891.3 | 935.45 | -196.98 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.098 | mm | 0.0164 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
