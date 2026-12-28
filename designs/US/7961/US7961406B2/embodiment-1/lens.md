# Miniature camera lens, 4 elements, 3.21 mm, f/2.8

- lens: US7961406B2/embodiment-1
- source: US7961406B2
- example: Embodiment 1 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.8
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.21 mm at f/2.8, with
a half field of 35.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.48741 | 0.47 | 1.544 / 55.9 | element 1, asphere |
| 2 | 59.7335 | 0.03 | air | asphere |
| 3 | infinity | 0.641 | air | stop |
| 4 | -0.78317 | 0.35 | 1.632 / 23.4 | element 2, asphere |
| 5 | -1.03843 | 0.03 | air | asphere |
| 6 | 4.0675 | 0.632 | 1.544 / 55.9 | element 3, asphere |
| 7 | -8.3056 | 0.341 | air | asphere |
| 8 | -100 | 0.556 | 1.632 / 23.4 | element 4, asphere |
| 9 | 2.99458 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.209 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.64312 | 2.05983E-03 | 4.38689E-02 | -3.01483E-01 | 0 | 0 | 0 | 0 |
| 2 | 9831.11 | -9.64001E-02 | -1.70388E-01 | -8.08614E-02 | 0 | 0 | 0 | 0 |
| 4 | -1.31866 | -6.90634E-02 | 3.44586E-01 | 3.14148E-01 | -8.17877E-03 | -1.0563E+00 | -2.218E+00 | 3.15573E+00 |
| 5 | -1.39121 | 2.29452E-02 | 2.10166E-01 | 1.89746E-01 | 2.81916E-02 | -1.63917E-01 | -1.34014E-01 | 1.09975E-01 |
| 6 | -9.14124 | 1.13156E-02 | 1.18631E-03 | -6.92112E-04 | 2.85671E-05 | 4.69629E-05 | -1.29087E-05 | 6.5666E-07 |
| 7 | -500 | 6.59157E-03 | -2.05575E-04 | -1.62252E-04 | -1.27911E-04 | -9.41612E-05 | -3.51411E-05 | -5.8792E-06 |
| 8 | 500 | -6.92771E-02 | 1.52196E-03 | 3.36222E-03 | 3.93199E-04 | -7.04064E-05 | -5.14384E-05 | -1.65023E-05 |
| 9 | -19.4208 | -5.76671E-02 | 3.53287E-03 | -2.38146E-04 | -7.71404E-05 | 4.28222E-06 | 7.17322E-06 | 2.06428E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.209 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07961406-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 3.1816. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 3.18155), `bf`
  (calculated 0.197752). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
