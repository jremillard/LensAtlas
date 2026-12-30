# Miniature camera lens, 9 elements, 3.285 mm, f/1.9

- lens: US11892597B2/embodiment-3
- source: US11892597B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.285
- f_number: 1.9
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 3.285 mm at f/1.9, with a
half field of 37.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.099 | 0.303 | 1.5584 / 54.16 | element 1, asphere |
| 2 | 3.614 | 0.017 | air | asphere |
| 3 | 2.097 | 0.2 | 1.6165 / 30.97 | element 2, asphere |
| 4 | 1.611 | 0.177 | air | asphere |
| 5 | 3.377 | 0.359 | 1.5584 / 54.16 | element 3, asphere |
| 6 | -6.534 | 0.058 | air | asphere |
| 7 | -11.631 | 0.186 | 1.575 / 41.49 | element 4, asphere |
| 8 | -11.983 | 0.385 | air | asphere |
| 9 | -27.335 | 0.419 | 1.5474 / 53.63 | element 5, asphere |
| 10 | -5.294 | 0.22 | air | asphere |
| 11 | -1.904 | 0.09 | 1.7283 / 28.41 | element 6, asphere |
| 12 | -4.802 | 0.015 | air | asphere |
| 13 | -138.731 | 0.287 | 1.6165 / 30.97 | element 7, asphere |
| 14 | -16.28 | 0.045 | air | asphere |
| 15 | 1.716 | 0.615 | 1.5644 / 43.75 | element 8, asphere |
| 16 | 15.411 | 0.46 | air | asphere |
| 17 | 16.033 | 0.2 | 1.5584 / 54.16 | element 9, asphere |
| 18 | 1.237 | 0.147 | air | asphere |
| 19 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 20 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2.0505E-01 | 1.4835E-02 | -2.2050E-03 | 1.3403E-01 | -3.8080E-01 | 4.8487E-01 | 1.6200E-01 | -1.0587E+00 | 1.0592E+00 | -3.4873E-01 |
| 2 | -4.2537E+01 | -4.3506E-01 | 4.0139E+00 | -1.9321E+01 | 6.3565E+01 | -1.4465E+02 | 2.2329E+02 | -2.2182E+02 | 1.2748E+02 | -3.2125E+01 |
| 3 | -2.1346E+01 | -3.6802E-01 | 3.3418E+00 | -1.6330E+01 | 5.3312E+01 | -1.2068E+02 | 1.8599E+02 | -1.8521E+02 | 1.0695E+02 | -2.7137E+01 |
| 4 | -9.4724E+00 | 8.9861E-02 | 7.1815E-02 | -1.8122E-01 | -9.8998E-01 | 5.3103E+00 | -1.1150E+01 | 1.2559E+01 | -7.5120E+00 | 1.8820E+00 |
| 5 | -3.6747E+01 | 3.7921E-02 | -1.2158E-01 | 8.2609E-02 | 1.1239E-01 | -1.0787E+00 | 2.9787E+00 | -3.6920E+00 | 2.2650E+00 | -5.7251E-01 |
| 6 | 3.2617E+01 | -1.4362E-01 | 1.5499E-01 | -5.2403E-01 | 2.5499E+00 | -8.3058E+00 | 1.6531E+01 | -1.8575E+01 | 1.0904E+01 | -2.6151E+00 |
| 7 | 9.9000E+01 | -1.1961E-01 | 1.1977E-01 | -1.3478E-01 | 6.4025E-01 | -2.9579E+00 | 7.3028E+00 | -9.0761E+00 | 5.4651E+00 | -1.2797E+00 |
| 8 | 9.9000E+01 | -8.6885E-02 | -2.7812E-02 | 4.6585E-02 | -2.9227E-01 | 5.9845E-01 | -7.1249E-01 | 7.2334E-01 | -5.4551E-01 | 1.7830E-01 |
| 9 | 9.9000E+01 | -1.4643E-01 | 5.3080E-02 | -5.5466E-01 | 1.7470E+00 | -3.4558E+00 | 4.4187E+00 | -3.3497E+00 | 1.3516E+00 | -2.2244E-01 |
| 10 | 1.3270E+01 | -1.4560E-01 | 8.0336E-02 | -5.9535E-01 | 1.1461E+00 | -8.0952E-01 | -1.4797E-01 | 5.7742E-01 | -3.3236E-01 | 6.4777E-02 |
| 11 | 3.0332E-01 | 7.1585E-03 | 3.1974E-02 | 1.7034E-01 | -1.4409E+00 | 3.7893E+00 | -4.8512E+00 | 3.2752E+00 | -1.1197E+00 | 1.5313E-01 |
| 12 | -8.8171E+00 | -2.6657E-01 | 1.0055E+00 | -2.1195E+00 | 2.2798E+00 | -8.5508E-01 | -6.1326E-01 | 8.1762E-01 | -3.4363E-01 | 5.2901E-02 |
| 13 | -9.9000E+01 | -1.5002E-01 | 1.0727E+00 | -2.9873E+00 | 4.6373E+00 | -4.6360E+00 | 3.0616E+00 | -1.2829E+00 | 3.0769E-01 | -3.2188E-02 |
| 14 | 9.9000E+01 | -5.6151E-02 | 6.9636E-02 | -6.2111E-02 | -7.6026E-02 | 2.6644E-01 | -3.2272E-01 | 2.0071E-01 | -6.2350E-02 | 7.6128E-03 |
| 15 | -1.0333E+01 | 6.5359E-02 | -3.7917E-01 | 5.5714E-01 | -7.4278E-01 | 8.3208E-01 | -6.4297E-01 | 3.0451E-01 | -8.0165E-02 | 9.0649E-03 |
| 16 | -5.4887E+01 | 2.1838E-01 | -4.7423E-01 | 4.3036E-01 | -2.5228E-01 | 1.0780E-01 | -3.5227E-02 | 8.2581E-03 | -1.1664E-03 | 7.1202E-05 |
| 17 | 3.9971E+01 | -3.8104E-01 | 6.3365E-02 | 2.3206E-01 | -2.5985E-01 | 1.3893E-01 | -4.2495E-02 | 7.5418E-03 | -7.2360E-04 | 2.9088E-05 |
| 18 | -3.6572E+00 | -3.3784E-01 | 2.7817E-01 | -1.4212E-01 | 5.0644E-02 | -1.3147E-02 | 2.4496E-03 | -3.0697E-04 | 2.2758E-05 | -7.4305E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.285 | mm | 0.0131 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The file had numbers of the table of inflection points as aspheric terms. All terms are now those
  of Table 10.
