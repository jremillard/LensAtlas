# Phone camera lens, 5 elements, 1.59 mm, f/2

- lens: US10509203B2/table-1
- source: US10509203B2
- example: Tables 1 and 2 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.59
- f_number: 2.0
- half_field_deg: 43.45
- wavelength_um: 0.5876
- reading: AI

## Description

A very small camera lens with five plastic lenses by Hon Hai, for phones.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.0 (focal length divided by entrance pupil diameter).
- Half field: 43.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.861 | 0.383 | 1.635 / 23.9 | asphere |
| 2 | 1.459 | 0.222 | air | asphere |
| 3 | infinity | -0.011 | air | stop |
| 4 | 3.105 | 0.377 | 1.544 / 56.1 | asphere |
| 5 | -1.59 | 0.037 | air | asphere |
| 6 | -3.076 | 0.222 | 1.583 / 29.9 | asphere |
| 7 | 2.754 | 0.048 | air | asphere |
| 8 | 8.509 | 0.978 | 1.544 / 56.1 | asphere |
| 9 | -0.46 | 0.036 | air | asphere |
| 10 | 1.919 | 0.343 | 1.636 / 23.9 | asphere |
| 11 | 0.457 | 0.276 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.1 |  |
| 13 | infinity | 0.352 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.742069 | 2.2376506E-01 | 1.4692532E-01 | -1.2285493E-01 | 2.1337963E-01 | 5.2381294E-01 | 8.4717319E-01 | -1.7157876E+00 |
| 2 | 7.220033 | 5.6438952E-01 | -1.1989029E+00 | 6.0100645E+00 | -1.47582E-02 | 2.0870057E+01 | -2.2592306E+02 | 0 |
| 4 | 0 | -5.3927E-02 | 2.6883002E+00 | -2.6580588E+01 | 5.7358851E+01 | 4.9466743E+02 | -2.4574169E+03 | 0 |
| 5 | 8.263497 | -3.3700365E-01 | 4.3363766E-02 | 3.4667315E+00 | 9.4202006E+00 | -5.5398174E+01 | -7.5943653E+01 | 1.1522042E+03 |
| 6 | 29.80445 | -8.9647309E-01 | 1.5614229E+00 | 7.4450083E-01 | -7.3656079E+00 | 6.5461045E+00 | 1.0185775E+02 | 0 |
| 7 | 0 | -4.4760751E-01 | 6.1328961E-01 | -6.6066655E-01 | -1.5284469E+00 | 3.1646031E+00 | 9.4974141E+00 | -1.6628407E+01 |
| 8 | 0 | 6.4852621E-02 | -3.1997051E-01 | -2.1038379E-01 | 2.0407319E+00 | 4.3469833E-01 | -3.0053178E+00 | -6.54465E-02 |
| 9 | -3.262759 | -5.7339933E-01 | 6.9839798E-01 | -6.7376505E-01 | 4.1872019E-01 | -1.5292333E-01 | 2.0942853E-01 | 4.8089992E-01 |
| 10 | 0 | -4.83432E-01 | 1.2582471E-01 | -5.51326E-02 | -1.53774E-02 | 4.3141293E-02 | 0 | 0 |
| 11 | -4.780612 | -2.1220601E-01 | 7.8478579E-02 | -2.749E-02 | 3.57652E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.59 | mm | 0.00636 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
