# Miniature camera lens, 6 elements, 5.55 mm, f/1.9

- lens: US11988820B2/example-3
- source: US11988820B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.55
- f_number: 1.9
- half_field_deg: 42.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 5.55 mm at f/1.9, with a half field of 42.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4765 | air | stop |
| 2 | 2.0695 | 0.7383 | 1.544 / 55.93 | element 1, asphere |
| 3 | 5.9928 | 0.1047 | air | asphere |
| 4 | 6.4562 | 0.2816 | 1.671 / 19.24 | element 2, asphere |
| 5 | 4.0462 | 0.4527 | air | asphere |
| 6 | 18.2168 | 0.419 | 1.535 / 55.69 | element 3, asphere |
| 7 | 18.3422 | 0.4113 | air | asphere |
| 8 | 4.3937 | 0.3706 | 1.639 / 23.52 | element 4, asphere |
| 9 | 4.1993 | 0.4748 | air | asphere |
| 10 | -40.6450 | 0.8411 | 1.535 / 55.69 | element 5, asphere |
| 11 | -1.8906 | 0.4764 | air | asphere |
| 12 | -11.2891 | 0.502 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.9085 | 0.3841 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 15 | infinity | 0.8343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.03044862 | -1.486449E-02 | 8.359853E-02 | -2.547581E-01 | 4.591043E-01 | -5.131651E-01 | 3.577432E-01 | -1.515698E-01 | 3.567434E-02 | -3.582858E-03 |
| 3 | 0.6559263 | -5.192397E-02 | 1.731479E-02 | 6.026117E-03 | 1.760693E-02 | -6.721573E-02 | 8.155421E-02 | -5.084632E-02 | 1.642907E-02 | -2.185601E-03 |
| 4 | 6.434472 | -7.285507E-02 | 4.654693E-02 | 8.681632E-03 | 1.821012E-02 | -9.598325E-02 | 1.246424E-01 | -7.984563E-02 | 2.644484E-02 | -3.633761E-03 |
| 5 | 0 | -2.715665E-02 | 4.182863E-02 | -4.915365E-02 | 2.225246E-01 | -4.813381E-01 | 5.624335E-01 | -3.738868E-01 | 1.341842E-01 | -2.01232E-02 |
| 6 | 0 | -3.991599E-02 | -4.744291E-02 | 1.618143E-01 | -2.719112E-01 | 2.239197E-01 | -6.718839E-02 | -2.428702E-02 | 2.160995E-02 | -3.85901E-03 |
| 7 | 0 | -7.414542E-02 | 8.854721E-02 | -1.785495E-01 | 2.421572E-01 | -2.182142E-01 | 1.23387E-01 | -4.103318E-02 | 6.965889E-03 | -3.875577E-04 |
| 8 | -2.375564 | -6.698946E-02 | -8.468068E-03 | 3.795149E-02 | -3.082981E-02 | 9.654828E-03 | 7.197293E-04 | -1.460135E-03 | 3.946512E-04 | -3.46964E-05 |
| 9 | -2.48687 | -4.49937E-02 | -4.123342E-02 | 6.890558E-02 | -5.512078E-02 | 2.714007E-02 | -8.536105E-03 | 1.655808E-03 | -1.785677E-04 | 8.132114E-06 |
| 10 | 0 | 2.398777E-02 | -3.236278E-02 | 1.149586E-02 | -1.586741E-03 | -3.349984E-04 | 1.894882E-04 | -3.377424E-05 | 2.760149E-06 | -8.73465E-08 |
| 11 | -6.053686 | -8.599449E-03 | 6.454813E-03 | -1.007169E-02 | 5.861357E-03 | -1.624093E-03 | 2.48981E-04 | -2.186536E-05 | 1.03779E-06 | -2.077386E-08 |
| 12 | 5.100305 | -5.454744E-02 | 5.064694E-03 | 2.301154E-03 | -6.334468E-04 | 7.120251E-05 | -4.159176E-06 | 1.174186E-07 | -7.868575E-10 | -1.963666E-11 |
| 13 | -7.844235 | -4.625892E-02 | 1.349516E-02 | -2.99149E-03 | 4.695067E-04 | -5.173139E-05 | 3.864072E-06 | -1.846243E-07 | 5.083933E-09 | -6.141322E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.55 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 5.16 mm.
