# Miniature camera lens, 5 elements, 1.89 mm, f/1.8

- lens: US12372755B2/embodiment-2
- source: US12372755B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.89
- f_number: 1.8
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 5 elements and 10 aspheric surfaces. The focal length is 1.89 mm at
f/1.8, with a half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.058 | 0.4 | 1.54 / 56 | element 1, asphere |
| 3 | 9.43 | 0.1 | air | asphere |
| 4 | 4.289 | 0.18 | 1.67 / 19.24 | element 2, asphere |
| 5 | 1.732 | 0.12 | air | asphere |
| 6 | 2.652 | 0.25 | 1.54 / 56 | element 3, asphere |
| 7 | 2.294 | 0.1 | air | asphere |
| 8 | 25.991 | 0.41 | 1.54 / 56 | element 4, asphere |
| 9 | -0.501 | 0.04 | air | asphere |
| 10 | 11.38 | 0.29 | 1.54 / 56 | element 5, asphere |
| 11 | 0.471 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 |  |
| 13 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.76649 | -1.5118E-01 | 2.7598E+00 | -2.6274E+01 | 1.1862E+02 | -2.7968E+02 | 2.4221E+02 | 0 |
| 3 | -97.812 | -5.2312E-01 | -5.4997E-01 | 1.6335E+00 | -1.4266E+01 | 4.2738E+01 | -4.2929E+01 | 0 |
| 4 | -99.8 | -8.5069E-01 | 8.2069E-01 | -1.9075E+00 | -1.2481E+01 | 8.8885E+01 | -1.0819E+02 | 0 |
| 5 | -38.021 | 1.6772E-01 | -3.0907E+00 | 1.9421E+01 | -7.073E+01 | 1.2833E+02 | -8.8563E+01 | 0 |
| 6 | -99.8 | -2.8532E-01 | 5.3149E-01 | 1.0151E+02 | 1.0151E+02 | -3.4242E+02 | 5.6606E+02 | -3.6316E+02 |
| 7 | -33.049 | -1.0015E+00 | 7.8493E+00 | -5.4674E+01 | 1.9642E+02 | -4.319E+02 | 5.557E+02 | -2.9623E+02 |
| 8 | -99.8 | -4.744E-01 | 3.953E+00 | -1.0237E+01 | -1.3929E+01 | 9.3407E+01 | -1.3649E+02 | 6.4815E+01 |
| 9 | -4.1194 | -2.7328E-01 | 2.2742E-01 | 6.4478E+00 | -1.6452E+01 | 1.6057E+01 | -6.6481E+00 | 8.073E-01 |
| 10 | 57.243 | -7.3447E-01 | 2.1493E-01 | 1.6615E+00 | -2.2875E+00 | 1.1857E+00 | -2.1917E-01 | -2.6677E-03 |
| 11 | -5.3658 | -5.6299E-01 | 8.746E-01 | -1.0593E+00 | 8.7718E-01 | -4.8096E-01 | 1.5121E-01 | -1.9737E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.00756 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.8989). The
  patent means something else, or the number was misread.
- A8 of surface 6: the text prints the same number for A8 and A10 (101.51), so A8 is a misprint. It
  stays as printed. With about -14.7 real rays reach one focus over the full aperture; with the
  printed number they miss it by up to a few tenths of a millimeter and more.
