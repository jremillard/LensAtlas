# Telephoto lens, 7 elements, 9.73 mm, f/3.475

- lens: US12574624B2/example-1
- source: US12574624B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.73
- f_number: 3.475
- half_field_deg: 12.98
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Samsung Electronics from a patent on folded telephoto lenses for telephones. It
has 7 elements and 8 aspheric surfaces. The focal length is 9.73 mm at f/3.475, with a half field of
12.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.98 degrees.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | even asphere | 2.39198 | 0.9602 | 1.56717 / 37.4 | element 1 |
| 3 | even asphere | -58.8504 | 0.05 | air |  |
| 4 | even asphere | 3.4621 | 0.41168 | 1.67074 / 19.24 | element 2 |
| 5 | even asphere | 1.80126 | 0.35095 | air |  |
| 6 | even asphere | -13.72389 | 0.37625 | 1.67074 / 19.24 | element 3 |
| 7 | even asphere | -3.35921 | 0.10092 | air |  |
| 8 | even asphere | -6.44467 | 0.35 | 1.67074 / 19.24 | element 4 |
| 9 | even asphere | 6.59759 | 0.5 | air |  |
| 10 | sphere | infinity | 1.2 | 1.94593 / 17.98 | prism |
| 11 | sphere | infinity | -1.2 | mirror | element 5 |
| 12 | sphere | infinity | -0.6 | air |  |
| 13 | sphere | infinity | -2.2 | 1.5168 / 64.17 | prism |
| 14 | sphere | infinity | 1.8 | mirror | element 6 |
| 15 | sphere | infinity | -0.9 | mirror | element 7 |
| 16 | sphere | infinity | 0 | air |  |
| 17 | sphere | infinity | 0 | air |  |
| 18 | sphere | infinity | -0.43269 | air | to the image |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0450896 | 5.4744E-03 | -1.66325E-02 | 3.80893E-02 | -5.0552E-02 | 3.80753E-02 | -1.4099E-02 | 9.79239E-04 | 8.32481E-04 | -1.753E-04 |
| 3 | -13.871 | -7.37513E-02 | 3.77928E-01 | -8.53122E-01 | 1.09324E+00 | -7.88205E-01 | 2.78636E-01 | -1.40389E-02 | -1.87788E-02 | 3.86649E-03 |
| 4 | -39.627 | -5.96554E-02 | 4.35788E-01 | -9.40087E-01 | 9.11147E-01 | -4.38248E-02 | -7.71345E-01 | 7.30864E-01 | -2.83478E-01 | 4.1293E-02 |
| 5 | -10.3648 | -3.67511E-02 | 5.13135E-01 | -1.26182E+00 | 1.72628E+00 | -7.31648E-01 | -1.38027E+00 | 2.11749E+00 | -1.11001E+00 | 2.07291E-01 |
| 6 | 22.439 | -3.16984E-01 | 1.0331E+00 | -2.04524E+00 | 4.1337E+00 | -7.41189E+00 | 8.99547E+00 | -6.62762E+00 | 2.68492E+00 | -4.59202E-01 |
| 7 | -22.3591 | -4.79497E-01 | 1.66934E+00 | -3.1157E+00 | 4.87427E+00 | -7.82473E+00 | 1.00064E+01 | -7.85074E+00 | 3.21812E+00 | -5.16612E-01 |
| 8 | -99 | -2.99946E-01 | 1.0375E+00 | -1.26376E+00 | -7.6916E-01 | 3.38959E+00 | -2.76255E+00 | 5.85461E-02 | 8.56664E-01 | -2.86224E-01 |
| 9 | 31.2155 | -3.06924E-02 | -6.18859E-02 | 6.18913E-01 | -2.42981E+00 | 4.86338E+00 | -5.5044E+00 | 3.52201E+00 | -1.17108E+00 | 1.52382E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.73 | mm | 0.0389 | printed | lens table of Example 1 in text.md |
| f_e1 | focal length of element 1 |  | 4.05 | mm | 0.041 | printed | table 2 |
| f_e2 | focal length of element 2 |  | -6.147 | mm | 0.061 | printed | table 2 |
| f_e3 | focal length of element 3 |  | 6.457 | mm | 0.065 | printed | table 2 |
| f_e4 | focal length of element 4 |  | -4.751 | mm | 0.048 | printed | table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints -0.0115 mm in the image row: a last small shift of the image plane. It is
  included in the last distance.
- The light path is folded by a prism with one reflection and then by a second prism with two. The
  surfaces are listed as printed; after an odd number of reflections the distances are negative. The
  patent prints the indices there with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
