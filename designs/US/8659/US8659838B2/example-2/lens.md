# Optical disc lens or collimator, 5 elements, 4.748 mm, f/2.88

- lens: US8659838B2/example-2
- source: US8659838B2
- example: Example 2, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.748
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup device provided with image pickup lens, and mobile terminal provided with image pickup
device". It has 5 elements and 10 aspheric surfaces. The focal length is 4.748 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.093 | 0.518 | 1.58913 / 61.24 | element 1, asphere |
| 2 | 305.69 | 0.064 | air | asphere |
| 3 | infinity | 0.414 | air | stop |
| 4 | -3.524 | 0.35 | 1.632 / 23.41 | element 2, asphere |
| 5 | 7160.168 | 0.158 | air | asphere |
| 6 | 5.164 | 1.139 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -2.255 | 0.088 | air | asphere |
| 8 | 28.008 | 0.399 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 6.7 | 1.152 | air | asphere |
| 10 | -102.361 | 0.619 | 1.5447 / 56.15 | element 5, asphere |
| 11 | 2.233 | 0.455 | air | asphere |
| 12 | infinity | 0.145 | 1.516 / 64.1 |  |
| 13 | infinity | 0.498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.4241 | -2.0579E-02 | -6.5954E-03 | -1.7022E-02 | 1.5702E-02 | -1.1341E-02 | 2.246E-03 | 0 |
| 2 | -535300 | -4.667E-02 | -2.8532E-03 | -2.8012E-02 | 5.4124E-02 | -5.2325E-02 | 1.8235E-02 | 0 |
| 4 | -3.846 | -6.4781E-02 | 1.176E-01 | -1.255E-01 | 8.2698E-02 | 5.1957E-03 | -3.3205E-02 | 0 |
| 5 | -2411200000 | -1.0389E-01 | 2.2431E-01 | -2.4444E-01 | 2.0334E-01 | -9.9205E-02 | 1.9871E-02 | -7.3342E-04 |
| 6 | -90.503 | -2.7118E-02 | 2.8755E-02 | -1.7438E-02 | 5.2812E-03 | -2.5675E-04 | -1.9077E-04 | 0 |
| 7 | -0.11139 | -1.3314E-02 | -2.7155E-03 | -9.125E-04 | -4.8037E-04 | -8.5373E-05 | 3.7482E-05 | 0 |
| 8 | 0 | -2.2349E-02 | -2.0542E-03 | -3.1736E-03 | 2.1273E-04 | 2.4503E-05 | -7.1008E-05 | 0 |
| 9 | 0 | -1.3116E-02 | -9.0098E-04 | -5.255E-04 | -8.1182E-05 | 2.7656E-05 | -1.6089E-06 | 0 |
| 10 | 0 | -1.2662E-01 | 2.3965E-02 | -1.9989E-03 | -2.0814E-04 | 9.4413E-05 | -6.6522E-06 | 0 |
| 11 | -8.8902 | -4.5365E-02 | 9.3394E-03 | -1.4017E-03 | 1.1564E-04 | -4.8278E-06 | 1.2485E-07 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -7.15304E-04 | 6.002E-04 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.748 | mm | 0.019 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.049 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | None deg | 3.528 | mm | 0.0706 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.248919). The
  patent means something else, or the number was misread.
