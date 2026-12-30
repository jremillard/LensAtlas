# Wide-angle lens, 5 elements, 3 mm, f/2.4

- lens: US10088653B2/example-1
- source: US10088653B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.4
- half_field_deg: 45.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.4, with a half field of 45.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.192 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0867 | 0.4159 | 1.5 / 81.6 | element 1, asphere |
| 2 | 3.0165 | 0.2601 | air | asphere |
| 3 | -7.4795 | 0.3087 | 1.54 / 56.1 | element 2, asphere |
| 4 | -2.3886 | 0.1547 | air | asphere |
| 5 | -1.1136 | 0.2236 | 1.64 / 23.5 | element 3, asphere |
| 6 | -1.6554 | 0.2162 | air | asphere |
| 7 | -7.0527 | 0.5164 | 1.54 / 56.1 | element 4, asphere |
| 8 | -1.3924 | 0.3545 | air | asphere |
| 9 | 1.8335 | 0.2445 | 1.54 / 56.1 | element 5, asphere |
| 10 | 0.6528 | 0.2465 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.4363 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2326 | 1.3767E-01 | 6.1768E-01 | -6.7302E+00 | 4.2966E+01 | -1.4295E+02 | 2.432E+02 | -1.6678E+02 |
| 2 | -0.2885 | 3.9916E-02 | 4.0865E-02 | 1.0276E-01 | -3.7643E+00 | 1.4487E+01 | -1.9841E+01 | -8.1047E+00 |
| 3 | 11.1977 | -2.1066E-01 | 1.8464E-01 | -6.809E+00 | 4.0095E+01 | -1.2353E+02 | 1.532E+02 | -5.9402E+01 |
| 4 | -9.8211 | -3.5616E-01 | -8.7125E-01 | 1.101E+01 | -6.7363E+01 | 2.057E+02 | -3.3011E+02 | 2.2166E+02 |
| 5 | -0.9701 | -4.5928E-01 | 2.6336E+00 | -1.5783E+01 | 6.9255E+01 | -1.8369E+02 | 2.5064E+02 | -1.3214E+02 |
| 6 | -3.9826 | -3.1652E-01 | 9.1303E-01 | -2.8497E+00 | 8.3432E+00 | -1.493E+01 | 1.3922E+01 | -5.0613E+00 |
| 7 | -48.9908 | 4.3589E-02 | -9.8024E-01 | 2.8448E+00 | -5.8608E+00 | 7.3961E+00 | -5.1553E+00 | 1.4866E+00 |
| 8 | -4.5555 | 4.8934E-02 | -2.8889E-01 | 1.8786E-01 | 6.8892E-02 | -1.2908E-01 | 5.789E-02 | -9.5115E-03 |
| 9 | -83.6932 | -6.8389E-01 | -5.6041E-01 | -2.3689E-01 | 6.1996E-02 | -1.0263E-02 | 9.9932E-04 | -4.3995E-05 |
| 10 | -6.5551 | -3.3112E-01 | 2.756E-01 | -1.445E-01 | 4.7221E-02 | -9.5605E-03 | 1.0903E-03 | -5.2675E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 6.29 | mm | 0.0503 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -6.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.08 | mm | 0.0246 | printed | lens table of Example 1 in text.md |
| f_element5 | focal length of element 5 in air |  | -2 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  6.36342), `f_element4` (calculated 3.11323). The patent means something else, or the number was
  misread.
- The paraxial focus is up to 0.07 mm in front of the printed image plane. The indices are printed
  with two decimals only, which explains it.
