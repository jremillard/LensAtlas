# Wide-angle lens, 7 elements, 1.56 mm, f/2.6

- lens: US11940601B2/example-4
- source: US11940601B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.56
- f_number: 2.6
- half_field_deg: 77.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 7 elements and 12 aspheric surfaces. The focal length is 1.56 mm at f/2.6, with a
half field of 77.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6837 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.1338 | 0.5218 | 1.54 / 55.7 | element 1, asphere |
| 2 | 2.8505 | 0.9372 | air | asphere |
| 3 | 5.4713 | 0.5235 | 1.54 / 55.7 | element 2, asphere |
| 4 | 2.0242 | 0.5724 | air | asphere |
| 5 | 3.8081 | 0.9417 | 1.73 / 28.3 | element 3 |
| 6 | -9.7902 | 0.6602 | air |  |
| 7 | 1.7271 | 0.6696 | 1.55 / 56.1 | element 4, asphere |
| 8 | -3.0347 | 0.025 | air | asphere |
| 9 | -5.8102 | 0.28 | 1.68 / 19.2 | element 5, asphere |
| 10 | 300.9895 | 0.177 | air | asphere |
| 11 | 8.0765 | 0.5482 | 1.55 / 56.1 | element 6, asphere |
| 12 | -6.6253 | 0.1272 | air | asphere |
| 13 | 3.339 | 0.5202 | 1.54 / 55.7 | element 7, asphere |
| 14 | 1.2659 | 0.146 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 |  |
| 16 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 9.3315E-03 | -4.035E-04 | 1.0843E-05 | -6.2591E-08 | 0 | 0 | 0 |
| 2 | -2.3253 | 2.0082E-02 | -5.1038E-03 | 1.4849E-03 | 0 | 0 | 0 | 0 |
| 3 | -2.24 | 6.2901E-02 | -4.782E-02 | 1.0303E-02 | -7.4433E-04 | 0 | 0 | 0 |
| 4 | 0.7211 | 9.7212E-02 | -2.6718E-02 | -2.8598E-02 | 1.0575E-02 | 0 | 0 | 0 |
| 7 | 3.0096 | -1.7959E-01 | 1.1341E+00 | -1.6609E+01 | 1.0965E+02 | -4.2738E+02 | 8.7794E+02 | -7.668E+02 |
| 8 | -122.2463 | -4.2467E+00 | 3.2743E+01 | -1.7364E+02 | 5.9497E+02 | -1.2879E+03 | 1.5918E+03 | -8.5543E+02 |
| 9 | 59.7435 | -3.338E+00 | 2.6528E+01 | -1.2789E+02 | 3.9138E+02 | -7.423E+02 | 7.9541E+02 | -3.6339E+02 |
| 10 | 166177.5216 | -4.8963E-01 | 3.0508E+00 | -7.4645E+00 | 5.4586E+00 | 1.4782E+01 | -3.4646E+01 | 2.2041E+01 |
| 11 | -43.4203 | -4.1119E-02 | 2.2275E-01 | -5.6075E-01 | 1.544E-01 | 0 | 0 | 0 |
| 12 | 21.0446 | -1.6162E-01 | 2.9651E-01 | 1.9851E-01 | -7.6954E-01 | 5.9158E-01 | -1.2622E-01 | -1.4842E-02 |
| 13 | -32.9651 | -7.7326E-01 | 5.7914E-01 | 3.4397E-01 | -1.1324E+00 | 1.1888E+00 | -5.9218E-01 | 1.1225E-01 |
| 14 | -0.3462 | -7.5163E-01 | 8.5817E-01 | -8.8431E-01 | 6.326E-01 | -2.9622E-01 | 7.9495E-02 | -9.3032E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.56 | mm | 0.00624 | printed | lens table of Example 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.86 | mm | 0.0309 | printed | lens table of Example 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.32 | mm | 0.0506 | printed | lens table of Example 4 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.85 | mm | 0.0308 | printed | lens table of Example 4 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.12 | mm | 0.017 | printed | lens table of Example 4 in text.md |
| f_element5 | focal length of element 5 in air |  | -8.39 | mm | 0.0671 | printed | lens table of Example 4 in text.md |
| f_element6 | focal length of element 6 in air |  | 6.75 | mm | 0.054 | printed | lens table of Example 4 in text.md |
| f_element7 | focal length of element 7 in air |  | -4.16 | mm | 0.0333 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.54683). The
  patent means something else, or the number was misread.
- Space behind surface 6: the patent prints 0.6837 up to the stop and -0.0235 from there, together
  0.6602. The file had only the first number.
