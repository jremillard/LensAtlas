# Miniature camera lens, 5 elements, 3.07 mm, f/2.4

- lens: US10088653B2/example-8
- source: US10088653B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.07
- f_number: 2.4
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.07 mm at f/2.4, with a half field
of 43.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1416 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0364 | 0.4542 | 1.5 / 81.6 | element 1, asphere |
| 2 | 2.4796 | 0.2029 | air | asphere |
| 3 | 1680.9108 | 0.2181 | 1.54 / 56.1 | element 2, asphere |
| 4 | -20.8185 | 0.2676 | air | asphere |
| 5 | 149.9723 | 0.2304 | 1.64 / 23.5 | element 3, asphere |
| 6 | 3.573 | 0.299 | air | asphere |
| 7 | 2.7603 | 0.6616 | 1.54 / 56.1 | element 4, asphere |
| 8 | -1.1323 | 0.2625 | air | asphere |
| 9 | -0.77 | 0.24 | 1.54 / 56.1 | element 5, asphere |
| 10 | 13.0166 | 0.2053 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.3336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.256 | 9.7464E-02 | 9.7213E-01 | -7.7623E+00 | 3.882E+01 | -1.1015E+02 | 1.6396E+02 | -9.8998E+01 |
| 2 | -25.2247 | 1.8914E-01 | -3.0115E-01 | -8.4802E-01 | 6.8059E+00 | -2.8282E+01 | 3.9061E+01 | -7.8052E+00 |
| 3 | -23.2158 | -2.6939E-01 | 1.2497E+00 | -1.4561E+01 | 7.488E+01 | -2.2395E+02 | 3.3855E+02 | -1.8204E+02 |
| 4 | 135.2716 | -2.038E-01 | -7.0164E-01 | 8.5127E+00 | -5.3167E+01 | 1.7462E+02 | -2.9374E+02 | 2.1015E+02 |
| 5 | 10497.0708 | -6.9573E-01 | 4.8616E-01 | 6.0678E-01 | -1.103E+01 | 3.6358E+01 | -5.3173E+01 | 2.8847E+01 |
| 6 | -7.256 | -6.9545E-01 | 1.0049E+00 | -1.8922E+00 | 2.4665E+00 | -1.5797E+00 | 4.3782E-01 | -4.5835E-02 |
| 7 | -2.574 | -2.2196E-01 | 2.2344E-01 | -2.779E-01 | 1.4562E-01 | -1.8783E-02 | -6.1743E-03 | 1.4189E-03 |
| 8 | -7.4399 | -3.8158E-01 | 7.2227E-01 | -6.508E-01 | 3.2098E-01 | -8.8488E-02 | 1.2715E-02 | -7.3509E-04 |
| 9 | -1.1887 | 2.2003E-01 | -5.3499E-02 | 5.9791E-03 | -3.5533E-04 | 8.7837E-06 | 4.9591E-07 | 1.9914E-07 |
| 10 | -789.1518 | 1.6302E-02 | -2.5234E-02 | 6.3645E-03 | -6.6904E-04 | 2.1401E-05 | -1.1554E-06 | -4.9321E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.07 | mm | 0.0123 | printed | lens table of Example 8 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | lens table of Example 8 in text.md |
| f_element2 | focal length of element 2 in air |  | 37.67 | mm | 0.301 | printed | lens table of Example 8 in text.md |
| f_element3 | focal length of element 3 in air |  | -5.68 | mm | 0.0454 | printed | lens table of Example 8 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.56 | mm | 0.0125 | printed | lens table of Example 8 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.32 | mm | 0.0106 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  38.0828), `f_element4` (calculated 1.58114), `f_element5` (calculated -1.33812). The patent means
  something else, or the number was misread.
- The paraxial focus is up to 0.07 mm in front of the printed image plane. The indices are printed
  with two decimals only, which explains it.
