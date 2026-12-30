# Miniature camera lens, 3 elements, 2.09 mm, f/2.95

- lens: US8786964B2/embodiment-3
- source: US8786964B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.09
- f_number: 2.95
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.09 mm at f/2.95, with a half field
of 32.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0285 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.823 | 0.32 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.466 | 0.057 | air | , asphere |
| 3 | -4.099 | 0.27 | 1.64 / 23.3 | element 2, asphere |
| 4 | 3.578 | 0.36 | air | asphere |
| 5 | -27.712 | 0.75 | 1.544 / 55.9 | element 3, asphere |
| 6 | 2.53 | 0.2 | air | asphere |
| 7 | infinity | 0.2 | 1.517 / 64.2 |  |
| 8 | infinity | 0.236 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.62938 | -2.6995E-01 | 7.7484E-01 | -1.6234E+01 | 2.7383E+01 | -1.9257E+01 | -3.9326E-04 | 0 |
| 2 | -29.05 | -5.5626E-01 | -6.4299E+00 | 7.8363E+01 | -2.3763E+02 | -2.7066E+02 | -3.838E-04 | 0 |
| 3 | -29.826 | -3.9023E-01 | 8.8638E+00 | -6.0647E+01 | 4.8468E+02 | -1.5206E+03 | -3.901E-04 | 0 |
| 4 | -1 | 2.6801E-01 | 3.0255E+00 | -2.9066E+00 | 6.023E+01 | -1.1475E+02 | -3.8731E-04 | 0 |
| 5 | -1 | -1.0073E+00 | -2.2003E+00 | 1.2438E+01 | -1.8569E+01 | -1.391E+02 | 1.5759E+01 | 7.6418E+02 |
| 6 | 2.4004 | -4.1539E-01 | 1.6023E-01 | -2.941E-01 | 2.1564E-01 | 1.04E-01 | -4.2798E-01 | 2.2504E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.09 | mm | 0.00836 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
