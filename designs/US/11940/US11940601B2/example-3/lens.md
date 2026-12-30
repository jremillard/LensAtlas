# Wide-angle lens, 7 elements, 1.61 mm, f/2.6

- lens: US11940601B2/example-3
- source: US11940601B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.61
- f_number: 2.6
- half_field_deg: 78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 12 aspheric surfaces. The focal length is 1.61 mm at f/2.6, with a
half field of 78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6605 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.3805 | 0.69 | 1.54 / 55.7 | element 1, asphere |
| 2 | 3.9849 | 0.7608 | air | asphere |
| 3 | 2.9721 | 0.5419 | 1.54 / 55.7 | element 2, asphere |
| 4 | 1.2448 | 0.7981 | air | asphere |
| 5 | 3.0009 | 0.6461 | 1.73 / 28.3 | element 3 |
| 6 | -49.2211 | 0.6354 | air |  |
| 7 | 2.4184 | 0.6696 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.7984 | 0.025 | air | asphere |
| 9 | -3.7786 | 0.28 | 1.68 / 19.2 | element 5, asphere |
| 10 | -205.8949 | 0.1084 | air | asphere |
| 11 | 8.0598 | 0.4565 | 1.55 / 56.1 | element 6, asphere |
| 12 | -4.3735 | 0.4299 | air | asphere |
| 13 | 2.5643 | 0.4425 | 1.54 / 55.7 | element 7, asphere |
| 14 | 1.1278 | 0.1657 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.4135E-03 | -4.7063E-04 | 1.4499E-05 | -1.4538E-07 | 0 | 0 | 0 |
| 2 | -3.1361 | 1.9737E-02 | -1.2855E-03 | 6.6404E-04 | 0 | 0 | 0 | 0 |
| 3 | -0.549 | 3.5862E-02 | -3.566E-02 | 7.1429E-03 | -4.6674E-04 | 0 | 0 | 0 |
| 4 | -0.4462 | 7.5168E-02 | -3.5972E-02 | -2.6123E-02 | 1.051E-02 | 0 | 0 | 0 |
| 7 | -13.28 | -8.1683E-02 | 1.1106E+00 | -1.9622E+01 | 1.3685E+02 | -5.547E+02 | 1.1793E+03 | -1.0562E+03 |
| 8 | 4.8292 | -1.689E+00 | 9.0594E+00 | -3.5112E+01 | 1.0222E+02 | -2.1968E+02 | 3.0123E+02 | -1.8956E+02 |
| 9 | 26.9557 | -1.1527E+00 | 5.6214E+00 | -1.3807E+01 | 1.7944E+01 | -3.2134E-01 | -2.7636E+01 | 2.4901E+01 |
| 10 | -142624440.458 | 2.4369E-01 | -1.3244E+00 | 4.9208E+00 | -9.5619E+00 | 1.0238E+01 | -4.8944E+00 | 5.6962E-02 |
| 11 | -48.7202 | 1.0288E-01 | -6.29E-01 | 8.597E-01 | -4.1018E-01 | 0 | 0 | 0 |
| 12 | -10.0147 | -1.8816E-01 | 3.1001E-01 | -9.4153E-02 | -1.2404E+00 | 2.7052E+00 | -2.2269E+00 | 6.9344E-01 |
| 13 | -32.7403 | -5.127E-01 | -1.2743E-01 | 1.5191E+00 | -2.619E+00 | 2.1397E+00 | -8.3467E-01 | 1.2509E-01 |
| 14 | -0.5527 | -7.7726E-01 | 7.8521E-01 | -6.5592E-01 | 3.7022E-01 | -1.3772E-01 | 2.9857E-02 | -2.8703E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.61 | mm | 0.00644 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.11 | mm | 0.0409 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -4.48 | mm | 0.0358 | printed | lens table of Example 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.87 | mm | 0.031 | printed | lens table of Example 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 2 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.67 | mm | 0.0454 | printed | lens table of Example 3 in text.md |
| f_element6 | focal length of element 6 in air |  | 5.26 | mm | 0.0421 | printed | lens table of Example 3 in text.md |
| f_element7 | focal length of element 7 in air |  | -4.2 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.59687). The
  patent means something else, or the number was misread.
- Space behind surface 6: the patent prints 0.6605 up to the stop and -0.0251 from there, together
  0.6354. The file had only the first number.
