# Miniature camera lens, 4 elements, 3.79 mm, f/2.8

- lens: US8102607B2/example-1
- source: US8102607B2
- example: Example 1, page 22 of the PDF
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Sanyo Electric Co., Ltd. from the patent "Lens unit and image capturing
device". It has 4 elements and 8 aspheric surfaces. The focal length is 3.79 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.018 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.24.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.149 | 0.614 | 1.531 / 56 | element 1, asphere |
| 2 | 206.194 | 0.043 | air | asphere |
| 3 | 215.053 | 0.322 | 1.6142 / 26 | element 2, asphere |
| 4 | 2.79 | 0.451 | air | asphere |
| 5 | -1.141 | 0.352 | 1.6142 / 26 | element 3, asphere |
| 6 | -1.716 | 0.502 | air | asphere |
| 7 | 1.829 | 0.806 | 1.531 / 56 | element 4, asphere |
| 8 | 1.979 | 0.092 | air | asphere |
| 9 | infinity | 0.3 | 1.523 / 58.6 |  |
| 10 | infinity | 0.795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.002373 | 5.306E-02 | -4.735E-01 | 2.159E+00 | -5.454E+00 | 6.947E+00 | -3.843E+00 | -3.133E-02 |
| 2 | 98830 | -1.526E-02 | -1.014E-01 | -1.728E-01 | 9.344E-02 | -4.04E-01 | 4.457E-01 | 0 |
| 3 | -1000 | 3.056E-02 | -6.841E-03 | -1.207E-01 | -5.793E-01 | 1.792E+00 | -1.51E-01 | 0 |
| 4 | 0.2435 | 1.304E-01 | -5.488E-01 | 4.486E+00 | -1.442E+01 | 1.907E+01 | 2.331E+00 | -1.397E+01 |
| 5 | -0.1408 | -8.182E-01 | 4.452E+00 | -2.452E+01 | 7.07E+01 | -9.018E+01 | 3.682E-01 | 6.611E+01 |
| 6 | 0.02819 | -5.554E-01 | 1.442E+00 | -3.605E+00 | 6.169E+00 | -5.609E+00 | 2.287E+00 | -1.343E-01 |
| 7 | -0.08585 | -4.115E-01 | 3.714E-01 | -2.949E-01 | 1.714E-01 | -6.389E-02 | 1.301E-02 | -1.087E-03 |
| 8 | -0.0271 | -2.498E-01 | 1.253E-01 | -5.793E-02 | 1.517E-02 | -1.729E-03 | -4.699E-05 | 1.355E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.795 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 22 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US08102607-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 9: 1.523 here, 1.53117 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.778141). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Field: the plots of the patent end at this height, and the text prints an image circle of 4.5.
