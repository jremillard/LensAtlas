# Projection zoom lens with an image inside, 23 elements, 1 to 2 mm, f/2 to 2.96

- lens: US10788654B2/example-4
- source: US10788654B2
- example: Example 4, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 2
- f_number: 2 to 2.96
- half_field_deg: 68.8 to 52.4
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 2 mm at f/2 to 2.96, with a half field of 68.8 to 52.4 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 34.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d20 | d28 | d30 | d38 | d41 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 68.8 | 5.83 | 9.58 | 0.11 | 3.36 | 0.35 | 115.6038 |
| 2 | 1.52 | 2.44 | 59.7 | 5.92 | 4.18 | 1.76 | 2.06 | 5.31 | 115.6038 |
| 3 | 2 | 2.96 | 52.4 | 6.51 | 1.11 | 2.06 | 0.11 | 9.43 | 115.6038 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.0232 | 1.0002 | 1.53158 / 55.08 | asphere |
| 2 | -4.7216 | 0.7498 | air | asphere |
| 3 | 17.5245 | 0.3002 | 1.60311 / 60.64 |  |
| 4 | 3.4909 | 0.9762 | air |  |
| 5 | 5.5623 | 0.3003 | 1.58913 / 61.13 |  |
| 6 | 2.6059 | 1.5789 | air |  |
| 7 | -13.8936 | 2.2232 | 1.804 / 46.58 |  |
| 8 | -9.5745 | 2.0906 | air |  |
| 9 | -13.8207 | 2.6678 | 1.80809 / 22.76 |  |
| 10 | -5.5762 | 1.3187 | air |  |
| 11 | 10.9204 | 2.0769 | 1.43875 / 94.66 |  |
| 12 | -4.9269 | 0.2447 | 1.84666 / 23.78 |  |
| 13 | -7.0438 | 0.0444 | air |  |
| 14 | 31.7294 | 0.2446 | 1.84666 / 23.78 |  |
| 15 | 4.739 | 2.735 | 1.497 / 81.61 |  |
| 16 | -8.0819 | 0.5898 | air |  |
| 17 | -5.1586 | 1.2229 | 1.51007 / 56.24 | asphere |
| 18 | -4.2232 | 3.3524 | air | asphere |
| 19 | 7.9886 | 2.1563 | 1.72916 / 54.68 |  |
| 20 | 46.4616 | d20 | air |  |
| 21 | -5.8619 | 0.474 | 1.51742 / 52.43 |  |
| 22 | 19.982 | 1.0714 | air |  |
| 23 | -23.9155 | 3.3346 | 1.7552 / 27.51 |  |
| 24 | -7.4105 | 0.0444 | air |  |
| 25 | 8.4326 | 2.182 | 1.804 / 46.58 |  |
| 26 | 37.1383 | 0.4804 | air |  |
| 27 | -76.1032 | 0.3335 | 1.5168 / 64.20 |  |
| 28 | 8.1542 | d28 | air |  |
| 29 | 18.0995 | 0.7246 | 1.755 / 52.32 |  |
| 30 | -26.6593 | d30 | air |  |
| 31 | 4.7507 | 1.2237 | 1.7725 / 49.60 |  |
| 32 | -12.9648 | 0.2247 | 1.62588 / 35.70 |  |
| 33 | 3.2154 | 1.9973 | air |  |
| 34 | infinity | 0.6671 | air | stop |
| 35 | -3.1808 | 0.2223 | 1.85478 / 24.80 |  |
| 36 | -35.4095 | 0.0445 | air |  |
| 37 | -77.6237 | 0.9274 | 1.59282 / 68.62 |  |
| 38 | -3.7088 | d38 | air |  |
| 39 | 17.4651 | 1.7735 | 1.43875 / 94.66 |  |
| 40 | -4.7181 | 0.2689 | 1.5168 / 64.20 |  |
| 41 | -8.7731 | d41 | air |  |
| 42 | 13.9313 | 1.1705 | 1.89286 / 20.36 |  |
| 43 | -60.5099 | 2.2231 | air |  |
| 44 | infinity | 5.5579 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.1112 | air |  |
| 46 | infinity | 0.6669 | 1.48749 / 70.24 | plane plate |
| 47 | infinity | 0.4113 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.893604627 | -1.34363807423E-02 | 4.404853706589E-02 | -1.154027732657E-02 | -9.170483211122E-04 | 9.007278233371E-04 | -7.677620871129E-05 | -3.202214336242E-05 | 6.405826593632E-06 | 3.981034550651E-07 | -1.986513201119E-07 | 6.230686419004E-09 | 3.000405214396E-09 | -2.617275013908E-10 | -1.888718327827E-11 | 3.098585504705E-12 | -1.569440566746E-14 | -1.294187648598E-14 | 5.069745537179E-16 |
| 2 | -0.746607869 | -6.616756051408E-03 | 2.45477460385E-02 | -5.876686387602E-04 | -2.857577450931E-03 | 4.58961744623E-04 | 1.088112298851E-04 | -2.555870329397E-05 | -3.241787065909E-06 | 9.802884036618E-07 | 4.758483243808E-08 | -2.215693536038E-08 | -3.297668558656E-10 | 3.393360025059E-10 | -5.63216331485E-12 | -2.817629651222E-12 | 1.01203103278E-13 | 1.101225978838E-14 | -5.843877705079E-16 |
| 17 | 0 | -4.913088136835E-03 | 1.534266618541E-02 | -6.826647030159E-03 | -4.083648962235E-05 | 2.85456491227E-03 | -1.238115424635E-03 | -2.785279841798E-04 | 2.822971751874E-04 | -2.304296543986E-06 | -3.597203507627E-05 | 4.52275734759E-06 | 2.542073836338E-06 | -5.363245197659E-07 | -8.461212386774E-08 | 2.712164273279E-08 | 3.557385698069E-10 | -5.172470451107E-10 | 3.112009760899E-11 |
| 18 | 0 | 5.335729105939E-04 | 3.933814228362E-03 | 9.368239257039E-03 | -8.69910268693E-03 | 2.921958230122E-03 | 1.311524596758E-03 | -1.434691215384E-03 | 2.258891667058E-04 | 2.049571706098E-04 | -9.076727784688E-05 | -4.264526368601E-06 | 9.755812642149E-06 | -1.349136350358E-06 | -3.812510831578E-07 | 1.105564549327E-07 | 6.731534720225E-11 | -2.524872094653E-09 | 2.175532973118E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 13 |
| f_2 | focal length | position 2 | 1.52 | mm | 0.00608 | printed | Table 13 |
| f_3 | focal length | position 3 | 2 | mm | 0.008 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
