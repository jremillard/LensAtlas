# Projection lens with an image inside, 16 elements, 1 mm, f/2.4

- lens: US10890691B2/example-2
- source: US10890691B2
- example: Example 2, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 68.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 16 elements with 4 aspheric surfaces. The
focal length is 1 mm at f/2.4, with a half field of 68.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 79.9475 from surface 1.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.7234 | 0.5352 | 1.6779 / 54.89 | asphere |
| 2 | 4.056 | 1.935 | air | asphere |
| 3 | 15.2922 | 0.4699 | 1.89286 / 20.36 |  |
| 4 | 3.6367 | 1.8891 | air |  |
| 5 | -5.0367 | 0.5081 | 1.72916 / 54.68 |  |
| 6 | -41.3377 | 3.7621 | 1.85025 / 30.05 |  |
| 7 | -8.0887 | 0.0943 | air |  |
| 8 | 9.3356 | 1.0194 | 1.804 / 46.58 |  |
| 9 | -36.3306 | 6.1132 | air |  |
| 10 | 49.5556 | 0.3767 | 1.84666 / 23.78 |  |
| 11 | 4.4103 | 2.4449 | 1.59282 / 68.62 |  |
| 12 | -5.5234 | 4.2394 | air |  |
| 13 | -43.7894 | 1.4113 | 1.58313 / 59.38 | asphere |
| 14 | -5.9331 | 0.0936 | air | asphere |
| 15 | 11.9994 | 1.9916 | 1.59282 / 68.62 |  |
| 16 | -19.3937 | 9.0077 | air |  |
| 17 | -5.639 | 0.9409 | 1.80518 / 25.42 |  |
| 18 | 18.25 | 3.4954 | 1.64769 / 33.79 |  |
| 19 | -6.4845 | 0.1632 | air |  |
| 20 | 25.5301 | 1.9036 | 1.80518 / 25.42 |  |
| 21 | -17.2972 | 8.4891 | air |  |
| 22 | infinity | 0.9409 | air | stop |
| 23 | -4.9351 | 0.3758 | 1.84666 / 23.78 |  |
| 24 | 8.1269 | 0.2497 | air |  |
| 25 | -33.1578 | 1.4187 | 1.59282 / 68.62 |  |
| 26 | -5.8473 | 0.1482 | air |  |
| 27 | 27.003 | 4.7032 | 1.59282 / 68.62 |  |
| 28 | -5.8025 | 0.0466 | air |  |
| 29 | 8.9142 | 1.4387 | 1.62041 / 60.29 |  |
| 30 | 38.8188 | 1.7871 | air |  |
| 31 | infinity | 8.7002 | 1.63854 / 55.38 | plane plate |
| 32 | infinity | 2.6363 | air |  |
| 33 | infinity | 0.5173 | 1.51633 / 64.14 | plane plate |
| 34 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.424459036134E-03 | 0 | -4.454830046423E-05 | 0 | 1.425265262233E-07 | 0 | 1.371306437308E-08 | 0 | -2.170490577948E-11 | 0 | -4.795525981496E-12 | 0 | 4.658085814078E-14 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 1.13459930796E-03 | 0 | -9.679801376807E-05 | 0 | 3.845783937354E-05 | 0 | -3.678418966588E-07 | 0 | -1.781596708245E-07 | 0 | 1.16164769413E-09 | 0 | 6.166093801526E-10 | 0 | 0 | 0 | 0 |
| 13 | -4.376988072 | 9.528860888492E-03 | 2.797932703491E-03 | -2.01614211518E-03 | 2.239707630531E-03 | -1.311358564912E-03 | -8.720628528504E-04 | 7.803777461083E-04 | 6.867947203287E-05 | -1.711854300705E-04 | 1.18295387087E-05 | 1.951027934444E-05 | -2.792159927043E-06 | -1.236607438586E-06 | 2.291955706456E-07 | 4.160575678808E-08 | -8.782826005318E-09 | -5.827438388101E-10 | 1.322139599254E-10 |
| 14 | -0.212798186 | 7.853911493286E-03 | 7.146295826835E-03 | 4.953269825209E-03 | -3.088265527167E-03 | -1.625954082732E-03 | 1.236946975319E-03 | 4.307731336383E-05 | -1.992042415635E-04 | 2.979714383583E-05 | 1.445968143059E-05 | -4.212098700827E-06 | -3.814468597209E-07 | 2.435552712624E-07 | -7.783273056747E-09 | -6.544276028068E-09 | 6.19881126621E-10 | 6.625275081798E-11 | -9.054427704936E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 1 | mm | 0.004 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
