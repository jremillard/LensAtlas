# Miniature camera lens, 6 elements, 11.5 mm, f/2.4

- lens: US12313821B2/table-1
- source: US12313821B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.5
- f_number: 2.4
- half_field_deg: 23.625
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by AAC from a patent on camera lenses that retract into a telephone. It has
6 elements and 12 aspheric surfaces. The focal length is 11.5 mm at f/2.4, with a half field of
23.625 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.327 | air |  |
| 2 | 2.64718 | 1.75 | 1.5444 / 55.82 | element 1, asphere |
| 3 | 7.67299 | 0.108 | air | asphere |
| 4 | -16.5594 | 0.38 | 1.6359 / 23.82 | element 2, asphere |
| 5 | 7.55284 | 0.62 | air | asphere |
| 6 | 3.20191 | 0.402 | 1.6501 / 21.44 | element 3, asphere |
| 7 | 2.76999 | 0.204 | air | asphere |
| 8 | 7.04221 | 0.716 | 1.6152 / 25.94 | element 4, asphere |
| 9 | 67.06866 | 0.726 | air | asphere |
| 10 | -3.85523 | 0.381 | 1.67 / 19.39 | element 5, asphere |
| 11 | -4.25262 | 0.573 | air | asphere |
| 12 | 6.00986 | 0.606 | 1.5444 / 55.82 | element 6, asphere |
| 13 | 4.7225 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 | filter |
| 15 | infinity | 4.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.3252E-04 | -1.071E-03 | 9.6084E-04 | -5.6415E-04 | 1.9911E-04 | -4.3335E-05 | 5.3764E-06 | -3.208E-07 | 4.1313E-09 |
| 3 | 0 | -3.2063E-02 | 2.647E-02 | -1.6289E-02 | 7.2976E-03 | -2.2248E-03 | 4.321E-04 | -5.0574E-05 | 3.248E-06 | -8.8235E-08 |
| 4 | 0 | 7.4586E-03 | 2.8174E-02 | -2.524E-02 | 1.1947E-02 | -3.2779E-03 | 4.8539E-04 | -2.6745E-05 | -1.5267E-06 | 1.9167E-07 |
| 5 | 0 | 3.0858E-02 | 3.1749E-02 | -4.7021E-02 | 4.347E-02 | -2.8808E-02 | 1.3481E-02 | -4.0696E-03 | 6.9956E-04 | -5.1361E-05 |
| 6 | 0 | -8.4964E-02 | 4.4509E-02 | -4.2074E-02 | 3.5385E-02 | -2.345E-02 | 1.1486E-02 | -3.7046E-03 | 6.8178E-04 | -5.3736E-05 |
| 7 | 0 | -1.3353E-01 | 5.1467E-02 | -8.1885E-03 | -7.4375E-03 | 9.4545E-03 | -5.4968E-03 | 1.7645E-03 | -2.9679E-04 | 2.0357E-05 |
| 8 | 0 | -5.026E-02 | 2.0827E-02 | 1.3185E-02 | -1.1161E-02 | 2.3284E-03 | 3.5129E-04 | -2.5064E-04 | 4.522E-05 | -2.9845E-06 |
| 9 | 0 | -9.2341E-03 | 1.7666E-02 | -6.2964E-03 | 4.009E-03 | -5.5211E-03 | 3.5506E-03 | -1.1632E-03 | 1.9486E-04 | -1.33E-05 |
| 10 | 0 | -2.9818E-02 | 6.7097E-02 | -7.0067E-02 | 5.8413E-02 | -3.6968E-02 | 1.5462E-02 | -4.0164E-03 | 5.8691E-04 | -3.6634E-05 |
| 11 | 0 | -4.9073E-02 | 6.6455E-02 | -4.8545E-02 | 2.7667E-02 | -1.2246E-02 | 3.6617E-03 | -6.7289E-04 | 6.8606E-05 | -2.9688E-06 |
| 12 | 0 | -1.0229E-01 | 4.506E-02 | -1.6157E-02 | 3.2462E-03 | 1.164E-04 | -2.8553E-04 | 8.142E-05 | -1.0535E-05 | 5.3475E-07 |
| 13 | 0 | -7.5377E-02 | 2.7944E-02 | -1.0316E-02 | 3.0242E-03 | -6.5577E-04 | 9.7944E-05 | -9.2638E-06 | 4.8312E-07 | -1.0121E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.5 | mm | 0.046 | printed | lens table of Embodiment 1 in text.md |
| f_e1 | focal length of element 1 |  | 6.613 | mm | 0.066 | printed | table 4 in text.md |
| f_e2 | focal length of element 2 |  | -8.108 | mm | 0.081 | printed | table 4 in text.md |
| f_e3 | focal length of element 3 |  | -49.912 | mm | 0.499 | printed | table 4 in text.md |
| f_e4 | focal length of element 4 |  | 12.732 | mm | 0.127 | printed | table 4 in text.md |
| f_e5 | focal length of element 5 |  | -100 | mm | 1 | printed | table 4 in text.md |
| f_e6 | focal length of element 6 |  | -48.559 | mm | 0.486 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is a row of its own. A negative distance to surface 1 means that it lies behind the
  vertex of that surface. The numbers of the surfaces here are one higher than in the table.
- The lens is given in the state for taking pictures. When it is put away, the last distance is 0.5
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
