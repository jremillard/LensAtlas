# Miniature camera lens, 5 elements, 4.392 mm, f/1.84

- lens: US8908289B2/example-5
- source: US8908289B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.392
- f_number: 1.84
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.392 mm at
f/1.84, with a half field of 27.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.8902 | 0.5 | 1.6317 / 23.3 | element 1, asphere |
| 2 | -12.6617 | 0.2 | air | asphere |
| 3 | 1.7281 | 1.399 | 1.5311 / 55.3 | element 2, asphere |
| 4 | -11.7659 | 0.35 | air | asphere |
| 5 | infinity | 0.253 | air | stop |
| 6 | -2.0367 | 0.52 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -5.4404 | 0.345 | air | asphere |
| 8 | 2.6439 | 0.662 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 19.8537 | 0.601 | air | asphere |
| 10 | -7.311 | 0.495 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 3.1368 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.089 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.6107932 | 0 | 2.428613E-02 | 0 | -1.848037E-03 | 0 | 8.977338E-05 | 0 |
| 2 | -1.184769 | 0 | 2.332814E-02 | 0 | 2.745246E-03 | 0 | -3.554416E-04 | 0 |
| 3 | -0.4098963 | -3.971974E-03 | 3.570397E-03 | -5.235463E-03 | 5.563884E-03 | 4.441802E-03 | -1.235852E-02 | 2.355361E-04 |
| 4 | 0.00000899999999993 | -7.428815E-03 | -5.467199E-03 | -9.263358E-03 | 7.396633E-03 | 5.451319E-03 | 1.01367E-03 | -2.699983E-03 |
| 6 | -0.9368988 | 0 | -3.829015E-02 | 0 | 8.738743E-02 | 0 | -3.531131E-02 | 0 |
| 7 | -0.7893684 | 0 | -9.502098E-02 | 0 | 1.579883E-01 | 0 | -1.111214E-01 | 0 |
| 8 | -0.3896739 | 0 | -1.337089E-01 | 0 | 7.540084E-02 | 0 | -4.236354E-02 | 0 |
| 9 | -0.869991 | 0 | -2.835569E-02 | 0 | -1.753996E-02 | 0 | 1.600633E-02 | 0 |
| 10 | -35.79209 | 0 | -1.677785E-01 | 0 | 5.048808E-02 | 0 | -1.442422E-03 | 0 |
| 11 | -26.69436 | 0 | -7.601736E-02 | 0 | 1.427084E-02 | 0 | -6.990032E-04 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -6.572286E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.473054E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.551463E-02 | -7.480081E-04 | -1.080126E-02 | 1.105417E-04 | 3.759198E-03 | 3.082359E-04 | -6.983956E-04 |
| 4 | -2.378179E-03 | 1.204678E-03 | 1.159315E-03 | -3.419068E-05 | -8.956651E-04 | 2.656654E-04 | 0 |
| 6 | -2.565177E-02 | 0 | 8.578194E-03 | 0 | 5.590527E-02 | 0 | -4.521175E-02 |
| 7 | 7.655667E-02 | 0 | -2.914876E-02 | 0 | -3.530397E-03 | 0 | 5.444274E-03 |
| 8 | 1.060092E-02 | 0 | 1.606645E-03 | 0 | -2.337278E-03 | 0 | 6.467468E-04 |
| 9 | -4.804559E-03 | 0 | -1.459053E-03 | 0 | 9.913261E-04 | 0 | -1.316843E-04 |
| 10 | -1.89774E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1.607618E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.392 | mm | 0.0176 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
