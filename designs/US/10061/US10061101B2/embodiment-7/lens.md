# Wide-angle lens, 6 elements, 0.69 mm, f/2.4

- lens: US10061101B2/embodiment-7
- source: US10061101B2
- example: Embodiment 7, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.69
- f_number: 2.4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Ultra-wide-angle lens
assembly". It has 6 elements and 11 aspheric surfaces. The focal length is 0.69 mm at f/2.4, with a
half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 0.3307 | 1.586 / 61.1 | element 1 |
| 2 | 0.5157 | 0.3986 | air | asphere |
| 3 | 1.2393 | 0.3 | 1.544 / 56.11 | element 2, asphere |
| 4 | 0.9081 | 0.0765 | air | asphere |
| 5 | 0.8399 | 0.6281 | 1.636 / 23.78 | element 3, asphere |
| 6 | 4.0977 | 0.2398 | air | asphere |
| 7 | infinity | 0.0353 | air | stop in the patent, stop |
| 8 | 1.4505 | 0.6104 | 1.544 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | -0.6172 | 0.034 | air | 8 in the patent, asphere |
| 10 | -0.6576 | 0.3 | 1.636 / 23.78 | 9 in the patent, element 5, asphere |
| 11 | -2.0059 | 0.0896 | air | 10 in the patent, asphere |
| 12 | 1.0311 | 0.4559 | 1.544 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 7.0546 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.3 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.4878 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.3644 | -9.8526E-02 | 2.2946E-02 | -2.3849E-02 | -3.9818E-02 | 3.9042E-02 | 2.6296E-12 |
| 3 | 0 | -1.4187E-01 | -4.1235E-03 | -4.6921E-02 | 1.9824E-02 | -8.6189E-05 | 0 |
| 4 | -0.5054 | 4.245E-01 | -6.7106E-01 | 1.345E-01 | -7.4784E-02 | -5.7448E-06 | 0 |
| 5 | -0.1904 | 2.9329E-02 | -2.333E-01 | -1.4517E-01 | 5.2545E-01 | 0 | 0 |
| 6 | -11.4832 | 2.8179E-01 | 1.679E+00 | -5.832E+00 | 1.9917E+01 | 0 | 0 |
| 8 | 1.4051 | 2.8285E-02 | -1.9718E+00 | 2.219E+01 | -7.7431E+01 | 0 | 0 |
| 9 | -0.4962 | -6.9603E-01 | 1.3722E+00 | -5.2083E+00 | 3.4272E+01 | 0 | 0 |
| 10 | 0.0315 | -1.3575E-02 | -3.0536E+00 | 8.8446E+00 | 2.4793E+01 | 0 | 0 |
| 11 | -0.4555 | -3.9566E-01 | 3.4116E-01 | -2.2214E-01 | 1.6187E+00 | 0 | 0 |
| 12 | -8.6043 | 4.3405E-02 | -4.5215E-01 | 1.7871E-01 | -1.4143E-01 | 5.4105E-05 | 0 |
| 13 | 0 | 3.6525E-01 | -8.5368E-01 | 5.6374E-01 | -1.7944E-01 | 3.6446E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.69 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -0.88 | mm | 0.00704 | printed | lens table of Embodiment 7 in text.md |
| f_element2 | focal length of element 2 in air |  | -9.14 | mm | 0.0731 | printed | lens table of Embodiment 7 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.53 | mm | 0.0122 | printed | lens table of Embodiment 7 in text.md |
| f_element4 | focal length of element 4 in air |  | 0.88 | mm | 0.00704 | printed | lens table of Embodiment 7 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.67 | mm | 0.0134 | printed | lens table of Embodiment 7 in text.md |
| f_element6 | focal length of element 6 in air |  | 2.15 | mm | 0.0172 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  1.54525), `f_element4` (calculated 0.888289), `f_element5` (calculated -1.68391). The patent means
  something else, or the number was misread.
