# Miniature camera lens, 5 elements, 3.367 mm, f/1.8

- lens: US10739564B2/embodiment-2
- source: US10739564B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.367
- f_number: 1.8
- half_field_deg: 40.605
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.367 mm at
f/1.8, with a half field of 40.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.381 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.605 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.227 | 0.58 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 4.541 | 0.078 | air | asphere |
| 3 | 188.524 | 0.201 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 6.258 | 0.382 | air | asphere |
| 5 | -6.05 | 0.252 | 2.024 / 20.41 | element 3, asphere |
| 6 | -7.825 | 0.327 | air | asphere |
| 7 | -5.671 | 0.572 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -0.96 | 0.311 | air | asphere |
| 9 | -2.629 | 0.299 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.518 | 0.326 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.466 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.020982 | -1.4909E-02 | 1.1384E-01 | -4.42E-01 | 1.0208E+00 | -1.4791E+00 | 1.2359E+00 | -5.0338E-01 |
| 2 | -56.157 | 7.4683E-03 | -3.3913E-01 | 1.4921E+00 | -3.9811E+00 | 6.2929E+00 | -5.3645E+00 | 1.83E+00 |
| 3 | 107.66 | -4.9118E-02 | 1.8143E-01 | 3.6997E-02 | -2.2432E-01 | 2.0694E-01 | 5.8421E-02 | -1.0872E-01 |
| 4 | 38.764 | -4.6105E-02 | 1.3238E+00 | -7.6257E+00 | 2.9275E+01 | -6.422E+01 | 7.5335E+01 | -3.6678E+01 |
| 5 | 56.619 | -2.3172E-01 | 5.6096E-01 | -3.9963E+00 | 1.6497E+01 | -3.8517E+01 | 4.7659E+01 | -2.4192E+01 |
| 6 | -2.7737 | -1.7444E-01 | -3.8413E-02 | 3.7854E-01 | -1.1199E+00 | 1.5887E+00 | -9.7555E-01 | 1.7475E-01 |
| 7 | -8.6633 | -7.6637E-02 | 1.1805E-01 | -1.8461E-01 | 1.8396E-01 | -9.118E-02 | 2.1367E-02 | -1.8954E-03 |
| 8 | -1.0019 | 2.5136E-01 | -2.5262E-01 | 2.4025E-01 | -1.3002E-01 | 4.0872E-02 | -7.1647E-03 | 5.411E-04 |
| 9 | -15.593 | -9.224E-02 | 3.8553E-02 | -6.5895E-03 | 1.039E-03 | -2.2077E-04 | 3.1058E-05 | -1.7039E-06 |
| 10 | -13.196 | -8.7552E-02 | 4.3913E-02 | -1.9056E-02 | 5.2651E-03 | -9.0578E-04 | 8.7472E-05 | -3.4362E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.367 | mm | 0.0135 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -9.705 | mm | 0.0776 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -27.842 | mm | 0.223 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.749 | mm | 0.014 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -9.79091). The patent means something else, or the number was misread.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Aperture: the F-number is calculated from the printed entrance pupil diameter of 1.87 mm. Field:
  the text gives a full field of 81.21 degrees.
